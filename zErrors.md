(analyzer) PS D:\Winprojects\analyzer> pytest src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
================================================= test session starts =================================================
platform win32 -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
rootdir: D:\Winprojects\analyzer
collected 405 items

src\tests\test_jalali_contract.py ......................F.                                                       [  5%]
src\tests\test_canonical_share_history.py .F.........FFFFF                                                       [  9%]
src\tests\test_canonical_stage5_adapter.py ..........F.                                                          [ 12%]
src\tests\test_share_history_ui.py .                                                                             [ 13%]
src\tests\test_stage1_database_integrity.py .....                                                                [ 14%]
src\tests\test_task017_model_constraints.py ..................                                                   [ 18%]
src\tests\test_canonical_writer.py .......................                                                       [ 24%]
src\tests\test_stage5_forecast.py .............................................................................. [ 43%]
................................................................................................................ [ 71%]
................................................................................................................ [ 99%]
....                                                                                                             [100%]

====================================================== FAILURES =======================================================
_____________________________ test_utc_cutoff_uses_tehran_local_date_at_midnight_boundary _____________________________

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
>           return resources.files(package_name).joinpath(resource_name).open("rb")
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:12:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:46: in wrapper
    return func(anchor)
           ^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:56: in files
    return from_package(resolve(anchor))
                        ^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\functools.py:912: in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:82: in _
    return importlib.import_module(cand)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'tzdata.zoneinfo.Asia', package = None

    def import_module(name, package=None):
        """Import a module.

        The 'package' argument is required when performing a relative import. It
        specifies the package to use as the anchor point from which to resolve the
        relative import to an absolute import.

        """
        level = 0
        if name.startswith('.'):
            if not package:
                raise TypeError("the 'package' argument is required to perform a "
                                f"relative import for {name!r}")
            for character in name:
                if character != '.':
                    break
                level += 1
>       return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       ModuleNotFoundError: No module named 'tzdata'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: ModuleNotFoundError

During handling of the above exception, another exception occurred:

cutoff = datetime.datetime(2025, 3, 20, 20, 29, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
>           local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
                                           ^^^^^^^^^^^^^^^^^^^^^^^

src\core\jalali.py:79:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
            return resources.files(package_name).joinpath(resource_name).open("rb")
        except (ImportError, FileNotFoundError, UnicodeEncodeError):
            # There are three types of exception that can be raised that all amount
            # to "we cannot find this key":
            #
            # ImportError: If package_name doesn't exist (e.g. if tzdata is not
            #   installed, or if there's an error in the folder name like
            #   Amrica/New_York)
            # FileNotFoundError: If resource_name doesn't exist in the package
            #   (e.g. Europe/Krasnoy)
            # UnicodeEncodeError: If package_name or resource_name are not UTF-8,
            #   such as keys containing a surrogate character.
>           raise ZoneInfoNotFoundError(f"No time zone found with key {key}")
E           zoneinfo._common.ZoneInfoNotFoundError: 'No time zone found with key Asia/Tehran'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:24: ZoneInfoNotFoundError

The above exception was the direct cause of the following exception:

    def test_utc_cutoff_uses_tehran_local_date_at_midnight_boundary():
        before_midnight = datetime(2025, 3, 20, 20, 29, tzinfo=timezone.utc)
        at_midnight = datetime(2025, 3, 20, 20, 30, tzinfo=timezone.utc)
>       assert jalali_date_at_utc_cutoff(before_midnight) == (1403, 12, 30)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\tests\test_jalali_contract.py:56:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

cutoff = datetime.datetime(2025, 3, 20, 20, 29, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
            local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
        except ZoneInfoNotFoundError as exc:
>           raise RuntimeError(
                "IANA timezone data is required; install project requirements including tzdata"
            ) from exc
E           RuntimeError: IANA timezone data is required; install project requirements including tzdata

src\core\jalali.py:81: RuntimeError
________________________ test_service_recording_precision_preserves_pit_correction_visibility _________________________

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
>           return resources.files(package_name).joinpath(resource_name).open("rb")
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:12:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:46: in wrapper
    return func(anchor)
           ^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:56: in files
    return from_package(resolve(anchor))
                        ^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\functools.py:912: in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:82: in _
    return importlib.import_module(cand)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'tzdata.zoneinfo.Asia', package = None

    def import_module(name, package=None):
        """Import a module.

        The 'package' argument is required when performing a relative import. It
        specifies the package to use as the anchor point from which to resolve the
        relative import to an absolute import.

        """
        level = 0
        if name.startswith('.'):
            if not package:
                raise TypeError("the 'package' argument is required to perform a "
                                f"relative import for {name!r}")
            for character in name:
                if character != '.':
                    break
                level += 1
>       return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       ModuleNotFoundError: No module named 'tzdata'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: ModuleNotFoundError

During handling of the above exception, another exception occurred:

cutoff = datetime.datetime(2025, 4, 1, 12, 0, 0, 101, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
>           local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
                                           ^^^^^^^^^^^^^^^^^^^^^^^

src\core\jalali.py:79:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
            return resources.files(package_name).joinpath(resource_name).open("rb")
        except (ImportError, FileNotFoundError, UnicodeEncodeError):
            # There are three types of exception that can be raised that all amount
            # to "we cannot find this key":
            #
            # ImportError: If package_name doesn't exist (e.g. if tzdata is not
            #   installed, or if there's an error in the folder name like
            #   Amrica/New_York)
            # FileNotFoundError: If resource_name doesn't exist in the package
            #   (e.g. Europe/Krasnoy)
            # UnicodeEncodeError: If package_name or resource_name are not UTF-8,
            #   such as keys containing a surrogate character.
>           raise ZoneInfoNotFoundError(f"No time zone found with key {key}")
E           zoneinfo._common.ZoneInfoNotFoundError: 'No time zone found with key Asia/Tehran'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:24: ZoneInfoNotFoundError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3182C0>, company_id = 1
cutoff = datetime.datetime(2025, 4, 1, 12, 0, 0, 101, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
>           cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\forecast\canonical_queries.py:106:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

cutoff = datetime.datetime(2025, 4, 1, 12, 0, 0, 101, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
            local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
        except ZoneInfoNotFoundError as exc:
>           raise RuntimeError(
                "IANA timezone data is required; install project requirements including tzdata"
            ) from exc
E           RuntimeError: IANA timezone data is required; install project requirements including tzdata

src\core\jalali.py:81: RuntimeError

The above exception was the direct cause of the following exception:

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF3182C0>, 1)
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001F2BF1CAA80>

    def test_service_recording_precision_preserves_pit_correction_visibility(
            share_session, monkeypatch):
        class FixedDateTime(datetime):
            ticks = 0

            @classmethod
            def now(cls, tz=None):
                cls.ticks += 1
                value = datetime(2025, 4, 1, 12, 0, 0, 100 + cls.ticks)
                return value.replace(tzinfo=tz) if tz is not None else value

        monkeypatch.setattr(share_history_service, "datetime", FixedDateTime)
        session, company_id = share_session
        original = record_share_observation(
            session, company_id=company_id, shares_outstanding=100,
            effective_jalali_date=(1404, 1, 1),
        )
        correction = record_share_observation(
            session, company_id=company_id, shares_outstanding=120,
            effective_jalali_date=(1404, 1, 1),
            supersedes_observation_id=original.share_observation_id,
        )
        original_time = datetime.fromisoformat(original.recorded_at_utc)
        correction_time = datetime.fromisoformat(correction.recorded_at_utc)
        assert original_time.microsecond != correction_time.microsecond
        assert original_time.replace(microsecond=0) == correction_time.replace(microsecond=0)

        cutoff_between = original_time + (correction_time - original_time) / 2
>       before_correction = load_canonical_share_history(
            session, company_id, cutoff=cutoff_between,
        )

src\tests\test_canonical_share_history.py:84:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3182C0>, company_id = 1
cutoff = datetime.datetime(2025, 4, 1, 12, 0, 0, 101, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
            cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
            start_row = session.get(CompanySoftwareLifecycle, company_id)
            if start_row is None:
                raise CanonicalShareReadError("CANONICAL_SHARE_USE_START_MISSING")
            start = validate_jalali_date((
                start_row.software_use_start_jalali_year,
                start_row.software_use_start_jalali_month,
                start_row.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except CanonicalShareReadError:
            raise
        except RuntimeError as exc:
>           raise CanonicalShareReadError("CANONICAL_SHARE_TIMEZONE_DATA_MISSING") from exc
E           src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING

src\forecast\canonical_queries.py:118: CanonicalShareReadError
______________________________ test_pit_reader_hides_correction_until_its_recording_time ______________________________

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
>           return resources.files(package_name).joinpath(resource_name).open("rb")
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:12:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:46: in wrapper
    return func(anchor)
           ^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:56: in files
    return from_package(resolve(anchor))
                        ^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\functools.py:912: in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:82: in _
    return importlib.import_module(cand)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'tzdata.zoneinfo.Asia', package = None

    def import_module(name, package=None):
        """Import a module.

        The 'package' argument is required when performing a relative import. It
        specifies the package to use as the anchor point from which to resolve the
        relative import to an absolute import.

        """
        level = 0
        if name.startswith('.'):
            if not package:
                raise TypeError("the 'package' argument is required to perform a "
                                f"relative import for {name!r}")
            for character in name:
                if character != '.':
                    break
                level += 1
>       return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       ModuleNotFoundError: No module named 'tzdata'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: ModuleNotFoundError

During handling of the above exception, another exception occurred:

cutoff = datetime.datetime(2025, 4, 10, 0, 0, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
>           local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
                                           ^^^^^^^^^^^^^^^^^^^^^^^

src\core\jalali.py:79:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
            return resources.files(package_name).joinpath(resource_name).open("rb")
        except (ImportError, FileNotFoundError, UnicodeEncodeError):
            # There are three types of exception that can be raised that all amount
            # to "we cannot find this key":
            #
            # ImportError: If package_name doesn't exist (e.g. if tzdata is not
            #   installed, or if there's an error in the folder name like
            #   Amrica/New_York)
            # FileNotFoundError: If resource_name doesn't exist in the package
            #   (e.g. Europe/Krasnoy)
            # UnicodeEncodeError: If package_name or resource_name are not UTF-8,
            #   such as keys containing a surrogate character.
>           raise ZoneInfoNotFoundError(f"No time zone found with key {key}")
E           zoneinfo._common.ZoneInfoNotFoundError: 'No time zone found with key Asia/Tehran'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:24: ZoneInfoNotFoundError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3D3B30>, company_id = 1
cutoff = datetime.datetime(2025, 4, 10, 0, 0, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
>           cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\forecast\canonical_queries.py:106:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

cutoff = datetime.datetime(2025, 4, 10, 0, 0, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
            local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
        except ZoneInfoNotFoundError as exc:
>           raise RuntimeError(
                "IANA timezone data is required; install project requirements including tzdata"
            ) from exc
E           RuntimeError: IANA timezone data is required; install project requirements including tzdata

src\core\jalali.py:81: RuntimeError

The above exception was the direct cause of the following exception:

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF3D3B30>, 1)

    def test_pit_reader_hides_correction_until_its_recording_time(share_session):
        session, company_id = share_session
        original = _insert_observation(
            session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
        )
        correction = _insert_observation(
            session, company_id, 120, (1404, 1, 1), datetime(2025, 4, 20),
            supersedes=original.share_observation_id,
        )

>       earlier = load_canonical_share_history(
            session, company_id, cutoff=datetime(2025, 4, 10, tzinfo=timezone.utc),
        )

src\tests\test_canonical_share_history.py:223:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3D3B30>, company_id = 1
cutoff = datetime.datetime(2025, 4, 10, 0, 0, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
            cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
            start_row = session.get(CompanySoftwareLifecycle, company_id)
            if start_row is None:
                raise CanonicalShareReadError("CANONICAL_SHARE_USE_START_MISSING")
            start = validate_jalali_date((
                start_row.software_use_start_jalali_year,
                start_row.software_use_start_jalali_month,
                start_row.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except CanonicalShareReadError:
            raise
        except RuntimeError as exc:
>           raise CanonicalShareReadError("CANONICAL_SHARE_TIMEZONE_DATA_MISSING") from exc
E           src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING

src\forecast\canonical_queries.py:118: CanonicalShareReadError
_______________________________ test_pit_reader_excludes_future_effective_observations ________________________________

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
>           return resources.files(package_name).joinpath(resource_name).open("rb")
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:12:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:46: in wrapper
    return func(anchor)
           ^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:56: in files
    return from_package(resolve(anchor))
                        ^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\functools.py:912: in wrapper
    return dispatch(args[0].__class__)(*args, **kw)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\resources\_common.py:82: in _
    return importlib.import_module(cand)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

name = 'tzdata.zoneinfo.Asia', package = None

    def import_module(name, package=None):
        """Import a module.

        The 'package' argument is required when performing a relative import. It
        specifies the package to use as the anchor point from which to resolve the
        relative import to an absolute import.

        """
        level = 0
        if name.startswith('.'):
            if not package:
                raise TypeError("the 'package' argument is required to perform a "
                                f"relative import for {name!r}")
            for character in name:
                if character != '.':
                    break
                level += 1
>       return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E       ModuleNotFoundError: No module named 'tzdata'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\importlib\__init__.py:90: ModuleNotFoundError

During handling of the above exception, another exception occurred:

cutoff = datetime.datetime(2025, 4, 1, 0, 0, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
>           local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
                                           ^^^^^^^^^^^^^^^^^^^^^^^

src\core\jalali.py:79:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

key = 'Asia/Tehran'

    def load_tzdata(key):
        from importlib import resources

        components = key.split("/")
        package_name = ".".join(["tzdata.zoneinfo"] + components[:-1])
        resource_name = components[-1]

        try:
            return resources.files(package_name).joinpath(resource_name).open("rb")
        except (ImportError, FileNotFoundError, UnicodeEncodeError):
            # There are three types of exception that can be raised that all amount
            # to "we cannot find this key":
            #
            # ImportError: If package_name doesn't exist (e.g. if tzdata is not
            #   installed, or if there's an error in the folder name like
            #   Amrica/New_York)
            # FileNotFoundError: If resource_name doesn't exist in the package
            #   (e.g. Europe/Krasnoy)
            # UnicodeEncodeError: If package_name or resource_name are not UTF-8,
            #   such as keys containing a surrogate character.
>           raise ZoneInfoNotFoundError(f"No time zone found with key {key}")
E           zoneinfo._common.ZoneInfoNotFoundError: 'No time zone found with key Asia/Tehran'

C:\Users\Papa\AppData\Local\Programs\Python\Python312\Lib\zoneinfo\_common.py:24: ZoneInfoNotFoundError

The above exception was the direct cause of the following exception:

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3A9370>, company_id = 1
cutoff = datetime.datetime(2025, 4, 1, 0, 0, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
>           cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

src\forecast\canonical_queries.py:106:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

cutoff = datetime.datetime(2025, 4, 1, 0, 0, tzinfo=datetime.timezone.utc)

    def jalali_date_at_utc_cutoff(cutoff: datetime) -> JalaliDate:
        """Map an aware cutoff instant to its Asia/Tehran Jalali calendar date."""
        if not isinstance(cutoff, datetime) or cutoff.tzinfo is None or cutoff.utcoffset() is None:
            raise ValueError("cutoff must be an aware datetime")
        try:
            local_date = cutoff.astimezone(ZoneInfo("Asia/Tehran")).date()
        except ZoneInfoNotFoundError as exc:
>           raise RuntimeError(
                "IANA timezone data is required; install project requirements including tzdata"
            ) from exc
E           RuntimeError: IANA timezone data is required; install project requirements including tzdata

src\core\jalali.py:81: RuntimeError

The above exception was the direct cause of the following exception:

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF3A9370>, 1)

    def test_pit_reader_excludes_future_effective_observations(share_session):
        session, company_id = share_session
        _insert_observation(
            session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
        )
        future = _insert_observation(
            session, company_id, 200, (1404, 1, 20), datetime(2025, 3, 23),
        )

>       result = load_canonical_share_history(
            session, company_id, cutoff=datetime(2025, 4, 1, tzinfo=timezone.utc),
        )

src\tests\test_canonical_share_history.py:243:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

session = <sqlalchemy.orm.session.Session object at 0x000001F2BF3A9370>, company_id = 1
cutoff = datetime.datetime(2025, 4, 1, 0, 0, tzinfo=datetime.timezone.utc)

    def load_canonical_share_history(
        session: Session,
        company_id: int,
        *,
        cutoff: datetime,
    ) -> CanonicalShareHistoryAtCutoff:
        """Resolve manual share observations visible and effective at ``cutoff``.

        The cutoff must be aware. SQLite's naive ``CURRENT_TIMESTAMP`` values are
        interpreted as UTC, matching the existing canonical publication-time
        comparison convention.
        """
        if type(company_id) is not int or company_id <= 0:
            raise CanonicalShareReadError("CANONICAL_SHARE_COMPANY_INVALID")
        if (not isinstance(cutoff, datetime) or cutoff.tzinfo is None
                or cutoff.utcoffset() is None):
            raise CanonicalShareReadError("CANONICAL_SHARE_CUTOFF_INVALID")
        try:
            cutoff_jalali = jalali_date_at_utc_cutoff(cutoff)
            start_row = session.get(CompanySoftwareLifecycle, company_id)
            if start_row is None:
                raise CanonicalShareReadError("CANONICAL_SHARE_USE_START_MISSING")
            start = validate_jalali_date((
                start_row.software_use_start_jalali_year,
                start_row.software_use_start_jalali_month,
                start_row.software_use_start_jalali_day,
            ), label="software_use_start_jalali")
        except CanonicalShareReadError:
            raise
        except RuntimeError as exc:
>           raise CanonicalShareReadError("CANONICAL_SHARE_TIMEZONE_DATA_MISSING") from exc
E           src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING

src\forecast\canonical_queries.py:118: CanonicalShareReadError
__________________ test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance ___________________

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF3C1EE0>, 1)

    def test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance(share_session):
        session, company_id = share_session
        period_id = _add_april_1404_period(session, company_id)
        first = _insert_observation(
            session, company_id, 100, (1404, 1, 1), datetime(2025, 3, 22),
        )
        second = _insert_observation(
            session, company_id, 200, (1404, 1, 11), datetime(2025, 3, 31),
        )

        result = load_canonical_weighted_shares(
            session, company_id, forecast_period_id=period_id,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

>       assert result.status == "AVAILABLE"
E       AssertionError: assert 'UNAVAILABLE' == 'AVAILABLE'
E
E         - AVAILABLE
E         + UNAVAILABLE
E         ? ++

src\tests\test_canonical_share_history.py:266: AssertionError
_______________________ test_canonical_weighted_average_does_not_back_project_first_observation _______________________

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF3C19A0>, 1)

    def test_canonical_weighted_average_does_not_back_project_first_observation(share_session):
        session, company_id = share_session
        period_id = _add_april_1404_period(session, company_id)
        _insert_observation(
            session, company_id, 100, (1404, 1, 2), datetime(2025, 3, 23),
        )

        result = load_canonical_weighted_shares(
            session, company_id, forecast_period_id=period_id,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )

        assert result.shares is None
        assert result.status == "UNAVAILABLE"
>       assert result.reason == "CANONICAL_SHARE_COVERAGE_START_MISSING"
E       AssertionError: assert 'CANONICAL_SH..._DATA_MISSING' == 'CANONICAL_SH...START_MISSING'
E
E         - CANONICAL_SHARE_COVERAGE_START_MISSING
E         ?                 ^ ^^^^^  ^  --
E         + CANONICAL_SHARE_TIMEZONE_DATA_MISSING
E         ?                 ^^^^^ ^  ^^

src\tests\test_canonical_share_history.py:290: AssertionError
_____________________________ test_canonical_weighted_average_preserves_zero_and_missing ______________________________

share_session = (<sqlalchemy.orm.session.Session object at 0x000001F2BF469430>, 1)

    def test_canonical_weighted_average_preserves_zero_and_missing(share_session):
        session, company_id = share_session
        period_id = _add_april_1404_period(session, company_id)
        zero = _insert_observation(
            session, company_id, 0, (1404, 1, 1), datetime(2025, 3, 22),
        )
        available_zero = load_canonical_weighted_shares(
            session, company_id, forecast_period_id=period_id,
            cutoff=datetime(2026, 1, 1, tzinfo=timezone.utc),
        )
>       assert available_zero.shares == 0
E       AssertionError: assert None == 0
E        +  where None = CanonicalWeightedShares(shares=None, status='UNAVAILABLE', reason='CANONICAL_SHARE_TIMEZONE_DATA_MISSING', window_start_jalali=(1404, 1, 1), window_end_jalali=(1404, 1, 31), total_days=0, observations_used=(), input_refs=()).shares

src\tests\test_canonical_share_history.py:303: AssertionError
_____________________ test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts ______________________

monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x000001F2BF479B50>

    def test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts(monkeypatch):
        from types import SimpleNamespace

        from src.forecast import service
        from src.forecast.canonical_adapter import CanonicalStage5Input, CanonicalWeightedShares

        bindings = _bindings()
        adapted = CanonicalStage5Input(
            facts={"REVENUE": 100, "OPERATING_PROFIT": 20, "NET_PROFIT": 10},
            input_refs=(ForecastInputRef("REVENUE", 1, datetime(2025, 1, 1), "canonical_financial_facts"),),
            periods=((1, (1404, 3, 31),
                      {"REVENUE": 100, "OPERATING_PROFIT": 20, "NET_PROFIT": 10},
                      (ForecastInputRef("REVENUE", 1, datetime(2025, 1, 1), "canonical_financial_facts"),)),),
        )
        monkeypatch.setattr(service, "load_industry_code", lambda *_: "BANK")
        monkeypatch.setattr(service, "load_share_history", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr(service, "load_financial_facts", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr(service, "load_financial_fact_periods", lambda *_args, **_kwargs: pytest.fail("legacy read"))
        monkeypatch.setattr("src.forecast.canonical_adapter.load_stage5_input", lambda *_args, **_kwargs: adapted)
        share_result = CanonicalWeightedShares(
            shares=0.0, status="AVAILABLE", reason=None,
            window_start_jalali=(1404, 1, 1), window_end_jalali=(1404, 1, 31),
            total_days=31,
            observations_used=((91, (1404, 1, 1), 0, datetime(2025, 1, 1, tzinfo=timezone.utc)),),
            input_refs=(ForecastInputRef(
                "canonical_share_observation:91:1404-01-01",
                available_at=datetime(2025, 1, 1, tzinfo=timezone.utc),
                source="canonical_share_history",
            ),),
        )
        monkeypatch.setattr(
            "src.forecast.canonical_adapter.load_canonical_weighted_shares",
            lambda *_args, **_kwargs: share_result,
        )
        captured = {}

        def fake_forecast(_self, *args, **_kwargs):
            captured.update(args[3])
            chain = SimpleNamespace(assumptions={})
            return SimpleNamespace(
                assumptions={}, scenario_forecasts=SimpleNamespace(
                    bear=chain, base=SimpleNamespace(assumptions={}),
                    bull=SimpleNamespace(assumptions={}),
                ),
            )

        monkeypatch.setattr(
            service.ForecastEngine, "generate_forecast",
            fake_forecast,
        )

        result = service.generate_forecast(
            object(), 7, 88, trend_result=None,
            data_cutoff_datetime=datetime(2025, 2, 1),
            canonical_metric_bindings=bindings,
        )

        assert captured["recent_run_rate_revenue"] == 100
        assert captured["forecast_weighted_average_shares"] == 0.0
>       assert [ref.source for ref in captured["input_refs"]][-1] == "canonical_share_history"
E       AssertionError: assert 'derived_from...nancial_facts' == 'canonical_share_history'
E
E         - canonical_share_history
E         + derived_from_normalized_financial_facts

src\tests\test_canonical_stage5_adapter.py:257: AssertionError
=============================================== short test summary info ===============================================
FAILED src/tests/test_jalali_contract.py::test_utc_cutoff_uses_tehran_local_date_at_midnight_boundary - RuntimeError: IANA timezone data is required; install project requirements including tzdata
FAILED src/tests/test_canonical_share_history.py::test_service_recording_precision_preserves_pit_correction_visibility - src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING
FAILED src/tests/test_canonical_share_history.py::test_pit_reader_hides_correction_until_its_recording_time - src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING
FAILED src/tests/test_canonical_share_history.py::test_pit_reader_excludes_future_effective_observations - src.forecast.canonical_queries.CanonicalShareReadError: CANONICAL_SHARE_TIMEZONE_DATA_MISSING
FAILED src/tests/test_canonical_share_history.py::test_canonical_weighted_average_uses_half_open_jalali_day_weights_and_provenance - AssertionError: assert 'UNAVAILABLE' == 'AVAILABLE'
FAILED src/tests/test_canonical_share_history.py::test_canonical_weighted_average_does_not_back_project_first_observation - AssertionError: assert 'CANONICAL_SH..._DATA_MISSING' == 'CANONICAL_SH...START_MISSING'
FAILED src/tests/test_canonical_share_history.py::test_canonical_weighted_average_preserves_zero_and_missing - AssertionError: assert None == 0
FAILED src/tests/test_canonical_stage5_adapter.py::test_generate_forecast_canonical_opt_in_never_reads_legacy_financial_facts - AssertionError: assert 'derived_from...nancial_facts' == 'canonical_share_history'
=========================================== 8 failed, 397 passed in 14.60s

## DB-IMPL-003 owner regression run — 2026-11-29

Command (executed by owner with the project virtual-environment interpreter):

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .pytest_db_impl_003_20261129 src/tests/test_jalali_contract.py src/tests/test_canonical_share_history.py src/tests/test_canonical_stage5_adapter.py src/tests/test_share_history_ui.py src/tests/test_stage1_database_integrity.py src/tests/test_task017_model_constraints.py src/tests/test_canonical_writer.py src/tests/test_stage5_forecast.py
```

Result: **405 passed in 712.59s (0:11:52); 0 failed.** This supersedes the earlier global-interpreter run (397 passed, 8 failed), whose failures were caused by missing `tzdata` in the global Python and the then-unfixed provenance ordering. The successful run used `.venv` and verifies the timezone and provenance fixes across the listed regression suites. No real/user database migration was executed by this test run.
