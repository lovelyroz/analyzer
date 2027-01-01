PS D:\winprojects\analyzer-pr32-test> Set-Location D:\winprojects\analyzer-pr32-test
>>
>> $py = "D:\winprojects\analyzer\Scripts\python.exe"
>>
>> & $py -m pip check
>>
>> & $py -m pip show SQLAlchemy pytest openpyxl jdatetime tzdata rfc8785 fastapi uvicorn httpx httpx2 finpy-tse
No broken requirements found.
Name: SQLAlchemy
Version: 2.0.54
Summary: Database Abstraction Library
Home-page: https://www.sqlalchemy.org
Author: Mike Bayer
Author-email: mike_mp@zzzcomputing.com
License: MIT
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: greenlet, typing-extensions
Required-by:
---
Name: pytest
Version: 9.1.1
Summary: pytest: simple powerful testing with Python
Home-page: https://docs.pytest.org/en/latest/
Author: Brianna Laugher, Bruno Oliveira, Floris Bruynooghe, Freya Bruhin, Holger Krekel, Others (See AUTHORS), Ronny Pfannschmidt
Author-email:
License-Expression: MIT
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: colorama, iniconfig, packaging, pluggy, pygments
Required-by:
---
Name: openpyxl
Version: 3.1.5
Summary: A Python library to read/write Excel 2010 xlsx/xlsm files
Home-page: https://openpyxl.readthedocs.io
Author: See AUTHORS
Author-email: charlie.clark@clark-consulting.eu
License: MIT
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: et-xmlfile
Required-by:
---
Name: jdatetime
Version: 6.1.1
Summary: Jalali datetime binding for python
Home-page: https://github.com/slashmili/python-jalali
Author:
Author-email: Milad Rastian <eslashmili@gmail.com>
License-Expression: PSF-2.0
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: jalali-core
Required-by: finpy_tse
---
Name: tzdata
Version: 2026.6
Summary: Provider of IANA time zone data
Home-page: https://github.com/python/tzdata
Author: Python Software Foundation
Author-email: datetime-sig@python.org
License: Apache-2.0
Location: D:\winprojects\analyzer\Lib\site-packages
Requires:
Required-by: pandas, persiantools, python-dateutil
---
Name: rfc8785
Version: 0.1.4
Summary: A pure-Python implementation of RFC 8785 (JSON Canonicalization Scheme)
Home-page: https://pypi.org/project/rfc8785
Author:
Author-email: Trail of Bits <opensource@trailofbits.com>
License:
Location: D:\winprojects\analyzer\Lib\site-packages
Requires:
Required-by:
---
Name: fastapi
Version: 0.168.4
Summary: FastAPI framework, high performance, easy to learn, fast to code, ready for production
Home-page: https://github.com/fastapi/fastapi
Author:
Author-email: Sebastián Ramírez <tiangolo@gmail.com>
License-Expression: MIT
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: annotated-doc, anyio, opentelemetry-api, pydantic, starlette, typing-extensions, typing-inspection
Required-by:
---
Name: uvicorn
Version: 0.58.0
Summary: The lightning-fast ASGI server.
Home-page: https://uvicorn.dev/
Author:
Author-email: Tom Christie <tom@tomchristie.com>
License-Expression: BSD-3-Clause
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: click, h11
Required-by:
---
Name: httpx
Version: 0.29.0
Summary: The next generation HTTP client.
Home-page: https://github.com/encode/httpx
Author:
Author-email: Tom Christie <tom@tomchristie.com>
License-Expression: BSD-3-Clause
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: anyio, certifi, httpcore, idna
Required-by:
---
Name: httpx2
Version: 2.18.2
Summary: The next generation HTTP client.
Home-page: https://github.com/pydantic/httpx2
Author:
Author-email: Tom Christie <tom@tomchristie.com>
License-Expression: BSD-3-Clause
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: anyio, httpcore2, idna, truststore, typing-extensions
Required-by:
---
Name: finpy_tse
Version: 1.2.10
Summary: A Python Module to Access Tehran Stock Exchange Historical and Real-Time Data
Home-page:
Author: ALI RAHIMI  AND  RASOOL GHAFOURI
Author-email: a.rahimi.aut@gmail.com
License: BSD (3-clause)
Location: D:\winprojects\analyzer\Lib\site-packages
Requires: aiohttp, asyncio, bs4, datetime, IPython, jdatetime, lxml, numpy, pandas, persiantools, requests, unsync, urllib3, XlsxWriter
Required-by: