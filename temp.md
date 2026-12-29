
(analyzer) PS D:\winprojects\analyzer> Select-String -Path .\logs\api-19988.log `
>>   -Pattern 'ingestion.market.acquire_industry|ingestion.market.persist_industry_acquisition' `
>>   -Context 3,8

  logs\api-19988.log:41:2026-12-29T19:34:09Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_opened request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:42:2026-12-29T19:34:09Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:43:2026-12-29T19:34:09Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=286d1d60aeea474eac86788abbaf0262 method=POST
> logs\api-19988.log:44:2026-12-29T19:34:09Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_started operation=ingestion.market.acquire_industry
  logs\api-19988.log:45:2026-12-29T19:34:09Z WARNING analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_rolled_back request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:46:2026-12-29T19:34:09Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
> logs\api-19988.log:47:2026-12-29T19:34:09Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_completed operation=ingestion.market.acquire_industry duration_ms=86.003
> logs\api-19988.log:48:2026-12-29T19:34:09Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_started operation=ingestion.market.persist_industry_acquisition
  logs\api-19988.log:49:2026-12-29T19:34:09Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:50:2026-12-29T19:34:09Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:51:2026-12-29T19:34:10Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_committed request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:52:2026-12-29T19:34:10Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:53:2026-12-29T19:34:10Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:54:2026-12-29T19:34:10Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:55:2026-12-29T19:34:10Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_committed request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:56:2026-12-29T19:34:10Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:57:2026-12-29T19:34:10Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:58:2026-12-29T19:34:10Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=286d1d60aeea474eac86788abbaf0262 method=POST
> logs\api-19988.log:59:2026-12-29T19:34:10Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_completed operation=ingestion.market.persist_industry_acquisition duration_ms=411.91
  logs\api-19988.log:60:2026-12-29T19:34:10Z INFO analyzer.api.requests pid=19988 thread=MainThread
api_request_completed request_id=286d1d60aeea474eac86788abbaf0262 method=POST status=200 duration_ms=600.8
  logs\api-19988.log:61:2026-12-29T19:34:10Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:62:2026-12-29T19:34:10Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_closed request_id=286d1d60aeea474eac86788abbaf0262 method=POST
  logs\api-19988.log:63:2026-12-29T19:34:34Z INFO analyzer.api.requests pid=19988 thread=MainThread
api_request_started request_id=0fae68b7c20e4074a2007b0793dbf0dc method=GET
  logs\api-19988.log:64:2026-12-29T19:34:34Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_opened request_id=0fae68b7c20e4074a2007b0793dbf0dc method=GET
  logs\api-19988.log:65:2026-12-29T19:34:34Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:66:2026-12-29T19:34:34Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=0fae68b7c20e4074a2007b0793dbf0dc method=GET
  logs\api-19988.log:67:2026-12-29T19:34:34Z INFO analyzer.api.diagnostics pid=19988 thread=AnyIO worker thread
log_diagnostics_accessed actor_user_id=1 component=api filter_severity=ANY filter_pid=ANY filter_operation_id=ANY
filter_request_id=ANY returned_count=66
  logs\api-19988.log:115:2026-12-29T19:37:50Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_opened request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:116:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:117:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
> logs\api-19988.log:118:2026-12-29T19:37:50Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_started operation=ingestion.market.acquire_industry
  logs\api-19988.log:119:2026-12-29T19:37:50Z WARNING analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_rolled_back request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:120:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
> logs\api-19988.log:121:2026-12-29T19:37:50Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_completed operation=ingestion.market.acquire_industry duration_ms=11.593
> logs\api-19988.log:122:2026-12-29T19:37:50Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_started operation=ingestion.market.persist_industry_acquisition
  logs\api-19988.log:123:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:124:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:125:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_committed request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:126:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:127:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:128:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:129:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_committed request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:130:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:131:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:132:2026-12-29T19:37:50Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
> logs\api-19988.log:133:2026-12-29T19:37:50Z INFO analyzer.service pid=19988 thread=AnyIO worker thread
service_operation_completed operation=ingestion.market.persist_industry_acquisition duration_ms=380.226
  logs\api-19988.log:134:2026-12-29T19:37:50Z INFO analyzer.api.requests pid=19988 thread=MainThread
api_request_completed request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST status=200 duration_ms=400.1
  logs\api-19988.log:135:2026-12-29T19:37:50Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_in pid=19988 connection_record=1896331540720
  logs\api-19988.log:136:2026-12-29T19:37:50Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_closed request_id=32fa657ee67745939d6637a05c0d3ce9 method=POST
  logs\api-19988.log:137:2026-12-29T19:38:14Z INFO analyzer.api.requests pid=19988 thread=MainThread
api_request_started request_id=6e89fcb3559e4c7aa8e29ed7c7b9fbdf method=GET
  logs\api-19988.log:138:2026-12-29T19:38:14Z INFO analyzer.api.database pid=19988 thread=AnyIO worker thread
db_session_opened request_id=6e89fcb3559e4c7aa8e29ed7c7b9fbdf method=GET
  logs\api-19988.log:139:2026-12-29T19:38:14Z INFO analyzer.database.pool pid=19988 thread=AnyIO worker thread
db_connection_checked_out pid=19988 connection_record=1896331540720
  logs\api-19988.log:140:2026-12-29T19:38:14Z INFO analyzer.database.session pid=19988 thread=AnyIO worker thread
db_transaction_started request_id=6e89fcb3559e4c7aa8e29ed7c7b9fbdf method=GET
  logs\api-19988.log:141:2026-12-29T19:38:14Z INFO analyzer.api.diagnostics pid=19988 thread=AnyIO worker thread
log_diagnostics_accessed actor_user_id=1 component=api filter_severity=ERROR filter_pid=500 filter_operation_id=ANY
filter_request_id=ANY returned_count=0