import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker

from src.authentication import (
    AuthenticationError, PrincipalMarketCorrectionAuthorizer,
    authenticate, change_own_credentials, create_initial_admin, create_user_as_admin, revoke_session,
)
from src.migrations.runner import MigrationRunner
from src.models.application_session import ApplicationSession
from src.models.application_user import ApplicationUser


@pytest.fixture
def auth_db():
    engine = create_engine("sqlite:///:memory:")
    assert MigrationRunner(engine).upgrade() == 29
    factory = sessionmaker(bind=engine, expire_on_commit=False)
    with factory() as session:
        yield session
    engine.dispose()


def test_initial_admin_login_creates_pbkdf2_account_and_revocable_session(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    user = auth_db.scalar(select(ApplicationUser))
    assert user.password_hash != "a-very-long-password"
    assert len(user.password_hash) == 64
    principal = authenticate(
        auth_db, username="root.admin", password="a-very-long-password"
    )
    assert principal.role == "ADMIN"
    assert principal.session_token
    authorizer = PrincipalMarketCorrectionAuthorizer(principal)
    assert authorizer.authorize_market_correction(auth_db, market_data_id=99) == (
        f"user:{user.user_id}:root.admin"
    )
    revoke_session(auth_db, principal)
    with pytest.raises(PermissionError, match="APPLICATION_SESSION_INVALID_OR_EXPIRED"):
        authorizer.authorize_market_correction(auth_db, market_data_id=99)


def test_wrong_password_locks_account_after_five_attempts(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    for _ in range(5):
        with pytest.raises(AuthenticationError, match="INVALID_CREDENTIALS"):
            authenticate(auth_db, username="root.admin", password="wrong-password")
    with pytest.raises(AuthenticationError, match="ACCOUNT_TEMPORARILY_LOCKED"):
        authenticate(auth_db, username="root.admin", password="a-very-long-password")


def test_viewer_cannot_correct_and_admin_can_create_market_approver(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    admin = authenticate(auth_db, username="root.admin", password="a-very-long-password")
    create_user_as_admin(
        auth_db, actor=admin, username="market.op", display_name="Market Operator",
        password="another-long-password", role="MARKET_APPROVER",
    )
    auth_db.commit()
    approver = authenticate(
        auth_db, username="market.op", password="another-long-password"
    )
    assert approver.has_permission("market.correction")
    assert not approver.has_permission("users.manage")
    viewer = ApplicationUser(
        username="read.only", display_name="Read Only",
        password_salt="0" * 48, password_hash="0" * 64,
        role="VIEWER", is_active=True,
    )
    auth_db.add(viewer)
    auth_db.commit()
    # A forged in-memory principal cannot pass the DB-backed live-session check.
    from src.authentication import AuthenticatedPrincipal
    forged = AuthenticatedPrincipal(
        user_id=viewer.user_id, username=viewer.username,
        display_name=viewer.display_name, role="ADMIN",
        session_token="not-a-real-session",
    )
    with pytest.raises(PermissionError):
        PrincipalMarketCorrectionAuthorizer(forged).authorize_market_correction(
            auth_db, market_data_id=1
        )


def test_initial_admin_can_only_be_bootstrapped_once(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    with pytest.raises(AuthenticationError, match="INITIAL_ADMIN_ALREADY_EXISTS"):
        create_initial_admin(
            auth_db, username="second.admin", display_name="Second Admin",
            password="another-long-password",
        )



def test_user_can_change_own_username_and_short_password_in_development(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    principal = authenticate(
        auth_db, username="root.admin", password="a-very-long-password"
    )
    change_own_credentials(
        auth_db, principal=principal,
        current_password="a-very-long-password",
        new_username="new.admin", new_password="7",
        allow_short_password=True,
    )
    auth_db.commit()
    with pytest.raises(PermissionError, match="APPLICATION_SESSION_INVALID_OR_EXPIRED"):
        from src.authentication import validate_principal
        validate_principal(auth_db, principal)
    with pytest.raises(AuthenticationError, match="INVALID_CREDENTIALS"):
        authenticate(auth_db, username="root.admin", password="7")
    updated = authenticate(auth_db, username="new.admin", password="7")
    assert updated.username == "new.admin"


def test_user_can_change_only_password_and_keep_username(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    principal = authenticate(
        auth_db, username="root.admin", password="a-very-long-password"
    )
    change_own_credentials(
        auth_db, principal=principal,
        current_password="a-very-long-password",
        new_username=None, new_password="6",
        allow_short_password=True,
    )
    auth_db.commit()
    updated = authenticate(auth_db, username="root.admin", password="6")
    assert updated.username == "root.admin"


def test_short_password_is_rejected_when_not_in_development(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    principal = authenticate(
        auth_db, username="root.admin", password="a-very-long-password"
    )
    with pytest.raises(AuthenticationError, match="PASSWORD_LENGTH_INVALID"):
        change_own_credentials(
            auth_db, principal=principal,
            current_password="a-very-long-password",
            new_username="root.admin", new_password="7",
            allow_short_password=False,
        )


def test_wrong_current_password_cannot_change_credentials(auth_db):
    create_initial_admin(
        auth_db, username="root.admin", display_name="Root Admin",
        password="a-very-long-password",
    )
    auth_db.commit()
    principal = authenticate(
        auth_db, username="root.admin", password="a-very-long-password"
    )
    with pytest.raises(AuthenticationError, match="CURRENT_PASSWORD_INVALID"):
        change_own_credentials(
            auth_db, principal=principal,
            current_password="incorrect-password",
            new_username="new.admin", new_password="another-long-password",
        )
