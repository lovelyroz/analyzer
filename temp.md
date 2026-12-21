**********************
Windows PowerShell transcript start
Start time: 20261221152235
Username: DESKTOP-QGC44BJ\Papa
RunAs User: DESKTOP-QGC44BJ\Papa
Configuration Name: 
Machine: DESKTOP-QGC44BJ (Microsoft Windows NT 10.0.19045.0)
Host Application: C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe
Process ID: 20612
PSVersion: 5.1.19041.6456
PSEdition: Desktop
PSCompatibleVersions: 1.0, 2.0, 3.0, 4.0, 5.0, 5.1.19041.6456
BuildVersion: 10.0.19041.6456
CLRVersion: 4.0.30319.42000
WSManStackVersion: 3.0
PSRemotingProtocolVersion: 2.3
SerializationVersion: 1.1.0.1
**********************
Transcript started, output file is D:\Winprojects\analyzer\temp.md
PS D:\winprojects\analyzer>
(analyzer) $patterns = @(
    'is_valid_jalali_components',
    'jalali',
    'market_daily',
    'fx_rates',
    'INSERT INTO market_daily',
    'INSERT INTO fx_rates',
    'UPDATE market_daily',
    'UPDATE fx_rates'
)

Get-ChildItem .\src -Recurse -File -Filter *.py |
    Select-String -Pattern $patterns |
    Select-Object Path, LineNumber, Line |
    Format-Table -Wrap

Path                                                                            LineNumber Line
----                                                                            ---------- ----
D:\winprojects\analyzer\src\companies\csv_import.py                                     13 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\companies\csv_import.py                                     26     "initial_share_effective
                                                                                           _jalali_date",
D:\winprojects\analyzer\src\companies\csv_import.py                                     27     "software_use_start_jala
                                                                                           li_date",
D:\winprojects\analyzer\src\companies\csv_import.py                                     48     initial_share_effective_
                                                                                           jalali_date: tuple[int,
                                                                                           int, int]
D:\winprojects\analyzer\src\companies\csv_import.py                                     49     software_use_start_jalal
                                                                                           i_date: tuple[int, int, int]
D:\winprojects\analyzer\src\companies\csv_import.py                                     81     validate_jalali_date(res
                                                                                           ult, label=field)
D:\winprojects\analyzer\src\companies\csv_import.py                                    150                     "initial
                                                                                           _share_effective_jalali_date
                                                                                           ", "software_use_start_jalal
                                                                                           i_date",
D:\winprojects\analyzer\src\companies\csv_import.py                                    174
                                                                                           share_date = _date(values["i
                                                                                           nitial_share_effective_jalal
                                                                                           i_date"],
                                                                                           "INITIAL_SHARE_DATE")
D:\winprojects\analyzer\src\companies\csv_import.py                                    175
                                                                                           software_date = _date(values
                                                                                           ["software_use_start_jalali_
                                                                                           date"],
                                                                                           "SOFTWARE_START_DATE")
D:\winprojects\analyzer\src\companies\csv_import.py                                    251                 initial_shar
                                                                                           e_effective_jalali_date=row.
                                                                                           initial_share_effective_jala
                                                                                           li_date,
D:\winprojects\analyzer\src\companies\csv_import.py                                    252                 software_use
                                                                                           _start_jalali_date=row.softw
                                                                                           are_use_start_jalali_date,
D:\winprojects\analyzer\src\companies\fiscal_calendar_service.py                        40     """Create or explicitly
                                                                                           change a company's
                                                                                           user-supplied Jalali start
                                                                                           month.
D:\winprojects\analyzer\src\companies\fiscal_year.py                                     1 """Deterministic
                                                                                           twelve-month Jalali
                                                                                           fiscal-year boundary
                                                                                           calculation.
D:\winprojects\analyzer\src\companies\fiscal_year.py                                     4 actual twelve-month
                                                                                           interval containing a given
                                                                                           Jalali date; it does not
                                                                                           infer
D:\winprojects\analyzer\src\companies\fiscal_year.py                                    13 from src.core.jalali import
                                                                                           JalaliDate,
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\companies\fiscal_year.py                                    19 ) -> tuple[JalaliDate,
                                                                                           JalaliDate]:
D:\winprojects\analyzer\src\companies\fiscal_year.py                                    20     """Return the inclusive
                                                                                           Jalali fiscal-year interval
                                                                                           containing a date.
D:\winprojects\analyzer\src\companies\fiscal_year.py                                    29     year, month, _day =
                                                                                           validate_jalali_date(
D:\winprojects\analyzer\src\companies\fiscal_year.py                                    34         raise
                                                                                           ValueError("fiscal year
                                                                                           start precedes the
                                                                                           supported Jalali calendar")
D:\winprojects\analyzer\src\companies\service.py                                        16 from src.core.jalali import
                                                                                           JalaliDate,
                                                                                           fiscal_year_bounds,
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\companies\service.py                                        22 JALALI_MONTH_NAMES = (
D:\winprojects\analyzer\src\companies\service.py                                       101 ) -> tuple[JalaliDate,
                                                                                           JalaliDate]:
D:\winprojects\analyzer\src\companies\service.py                                       102     """Resolve the
                                                                                           company's twelve-month
                                                                                           Jalali fiscal year from
                                                                                           canonical config."""
D:\winprojects\analyzer\src\companies\service.py                                       120     initial_share_effective_
                                                                                           jalali_date: tuple[int,
                                                                                           int, int],
D:\winprojects\analyzer\src\companies\service.py                                       121     software_use_start_jalal
                                                                                           i_date: tuple[int, int,
                                                                                           int],
D:\winprojects\analyzer\src\companies\service.py                                       190         software_start =
                                                                                           validate_jalali_date(
D:\winprojects\analyzer\src\companies\service.py                                       191             software_use_sta
                                                                                           rt_jalali_date, label="softw
                                                                                           are_use_start_jalali_date",
D:\winprojects\analyzer\src\companies\service.py                                       193         share_effective =
                                                                                           validate_jalali_date(
D:\winprojects\analyzer\src\companies\service.py                                       194             initial_share_ef
                                                                                           fective_jalali_date, label="
                                                                                           initial_share_effective_jala
                                                                                           li_date",
D:\winprojects\analyzer\src\companies\service.py                                       197         raise CompanyConfigu
                                                                                           rationError("COMPANY_INITIAL
                                                                                           _JALALI_DATE_INVALID") from
                                                                                           exc
D:\winprojects\analyzer\src\companies\service.py                                       207         software_use_start_j
                                                                                           alali_year=software_start[0]
                                                                                           ,
D:\winprojects\analyzer\src\companies\service.py                                       208         software_use_start_j
                                                                                           alali_month=software_start[1
                                                                                           ],
D:\winprojects\analyzer\src\companies\service.py                                       209         software_use_start_j
                                                                                           alali_day=software_start[2],
D:\winprojects\analyzer\src\companies\service.py                                       222             effective_jalali
                                                                                           _date=share_effective,
D:\winprojects\analyzer\src\companies\service.py                                       262
                                                                                           validate_jalali_date((
D:\winprojects\analyzer\src\companies\service.py                                       263             lifecycle.softwa
                                                                                           re_use_start_jalali_year,
D:\winprojects\analyzer\src\companies\service.py                                       264             lifecycle.softwa
                                                                                           re_use_start_jalali_month,
D:\winprojects\analyzer\src\companies\service.py                                       265             lifecycle.softwa
                                                                                           re_use_start_jalali_day,
D:\winprojects\analyzer\src\companies\service.py                                       266         ), label="software_u
                                                                                           se_start_jalali_date")
D:\winprojects\analyzer\src\companies\service.py                                       279             effective =
                                                                                           validate_jalali_date((
D:\winprojects\analyzer\src\companies\service.py                                       280
                                                                                           row.effective_jalali_year,
                                                                                           row.effective_jalali_month,
D:\winprojects\analyzer\src\companies\service.py                                       281
                                                                                           row.effective_jalali_day,
D:\winprojects\analyzer\src\core\jalali.py                                               1 """Shared Jalali (Persian)
                                                                                           calendar date contract.
D:\winprojects\analyzer\src\core\jalali.py                                               3 A ``JalaliDate`` is a plain
                                                                                           ``(year, month, day)``
                                                                                           tuple of integers. Values
                                                                                           are
D:\winprojects\analyzer\src\core\jalali.py                                               5 constructed from, or
                                                                                           inferred for, Jalali
                                                                                           components. This module
                                                                                           depends only
D:\winprojects\analyzer\src\core\jalali.py                                              16 JalaliDate = Tuple[int,
                                                                                           int, int]
D:\winprojects\analyzer\src\core\jalali.py                                              19 def is_valid_jalali_componen
                                                                                           ts(year: int, month: int,
                                                                                           day: int) -> bool:
D:\winprojects\analyzer\src\core\jalali.py                                              20     """Return whether
                                                                                           integer components form a
                                                                                           real Jalali calendar date.
D:\winprojects\analyzer\src\core\jalali.py                                              34 def
                                                                                           validate_jalali_date(value:
                                                                                           object, *, label: str) ->
                                                                                           JalaliDate:
D:\winprojects\analyzer\src\core\jalali.py                                              35     """Return ``value``
                                                                                           unchanged if it is a valid
                                                                                           ``JalaliDate``.
D:\winprojects\analyzer\src\core\jalali.py                                              47     if not is_valid_jalali_c
                                                                                           omponents(year, month, day):
D:\winprojects\analyzer\src\core\jalali.py                                              48         raise
                                                                                           ValueError(f"{label} is not
                                                                                           a valid Jalali date:
                                                                                           {value!r}")
D:\winprojects\analyzer\src\core\jalali.py                                              52 def
                                                                                           jalali_day_number(value:
                                                                                           object, *, label: str =
                                                                                           "jalali_date") -> int:
D:\winprojects\analyzer\src\core\jalali.py                                              53     """Return jdatetime's
                                                                                           proleptic Jalali ordinal
                                                                                           for a validated date.
D:\winprojects\analyzer\src\core\jalali.py                                              56     callers never construct
                                                                                           a Gregorian date from
                                                                                           Jalali components. Its
D:\winprojects\analyzer\src\core\jalali.py                                              60     year, month, day =
                                                                                           validate_jalali_date(value,
                                                                                           label=label)
D:\winprojects\analyzer\src\core\jalali.py                                              64 def
                                                                                           jalali_days_between(start:
                                                                                           object, end: object) -> int:
D:\winprojects\analyzer\src\core\jalali.py                                              65     """Return elapsed days
                                                                                           from Jalali ``start`` to
                                                                                           ``end`` (end exclusive)."""
D:\winprojects\analyzer\src\core\jalali.py                                              66     distance =
                                                                                           jalali_day_number(end,
                                                                                           label="jalali_end") -
                                                                                           jalali_day_number(
D:\winprojects\analyzer\src\core\jalali.py                                              67         start,
                                                                                           label="jalali_start",
D:\winprojects\analyzer\src\core\jalali.py                                              70         raise
                                                                                           ValueError("jalali_end
                                                                                           precedes jalali_start")
D:\winprojects\analyzer\src\core\jalali.py                                              74 def fiscal_year_bounds(start
                                                                                           _year: int, start_month:
                                                                                           int) -> tuple[JalaliDate,
                                                                                           JalaliDate]:
D:\winprojects\analyzer\src\core\jalali.py                                              75     """Return the
                                                                                           twelve-month Jalali
                                                                                           fiscal-year interval for a
                                                                                           company setting."""
D:\winprojects\analyzer\src\core\jalali.py                                              84         if is_valid_jalali_c
                                                                                           omponents(end_year,
                                                                                           end_month, end_day):
D:\winprojects\analyzer\src\core\jalali.py                                              86     raise ValueError("could
                                                                                           not determine Jalali
                                                                                           fiscal-year end")
D:\winprojects\analyzer\src\core\jalali.py                                              89 def jalali_date_at_utc_cutof
                                                                                           f(cutoff: datetime) ->
                                                                                           JalaliDate:
D:\winprojects\analyzer\src\core\jalali.py                                              90     """Map an aware cutoff
                                                                                           instant to its Asia/Tehran
                                                                                           Jalali calendar date."""
D:\winprojects\analyzer\src\core\jalali.py                                             100     return
                                                                                           validate_jalali_date(
D:\winprojects\analyzer\src\core\jalali.py                                             101         (converted.year,
                                                                                           converted.month,
                                                                                           converted.day),
                                                                                           label="cutoff_jalali_date",
D:\winprojects\analyzer\src\decision\service.py                                          1 """Reusable orchestration
                                                                                           boundary from Jalali-priced
                                                                                           valuation to Stage 9."""
D:\winprojects\analyzer\src\decision\service.py                                         11 from src.ingestion.market.qu
                                                                                           eries import JalaliDate
D:\winprojects\analyzer\src\decision\service.py                                         15 from src.valuation.service
                                                                                           import calculate_valuation_a
                                                                                           s_of_jalali
D:\winprojects\analyzer\src\decision\service.py                                         26 def calculate_decision_as_of
                                                                                           _jalali(
D:\winprojects\analyzer\src\decision\service.py                                         29     as_of_jalali_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\decision\service.py                                         56     valuation = calculate_va
                                                                                           luation_as_of_jalali(
D:\winprojects\analyzer\src\decision\service.py                                         61         as_of_jalali_date,
D:\winprojects\analyzer\src\decision\__init__.py                                         8 from src.decision.service
                                                                                           import
                                                                                           ValuationDecisionResult, cal
                                                                                           culate_decision_as_of_jalali
D:\winprojects\analyzer\src\decision\__init__.py                                        15     "calculate_decision_as_o
                                                                                           f_jalali",
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               15 from src.core.jalali import
                                                                                           (
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               16
                                                                                           is_valid_jalali_components,
                                                                                           jalali_day_number,
                                                                                           jalali_days_between,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               17     validate_jalali_date,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               21
                                                                                           CanonicalShareReadError,
                                                                                           _is_jalali_month_end,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               58     period_end_jalali:
                                                                                           tuple[int, int, int] | None
                                                                                           = None
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               63     """In-memory Stage 5
                                                                                           facts, ordered by Jalali
                                                                                           period end.
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               79     window_start_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               80     window_end_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               89
                                                                                           "window_start_jalali":
                                                                                           self.window_start_jalali,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               90
                                                                                           "window_end_jalali":
                                                                                           self.window_end_jalali,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                               95
                                                                                           "effective_jalali":
                                                                                           effective,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              116
                                                                                           target_period_start_jalali:
                                                                                           tuple[int, int, int] | None
                                                                                           = None,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              117
                                                                                           target_period_end_jalali:
                                                                                           tuple[int, int, int] | None
                                                                                           = None,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              126     if
                                                                                           target_period_start_jalali
                                                                                           is None or
                                                                                           target_period_end_jalali is
                                                                                           None:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              132         start = validate_jal
                                                                                           ali_date(target_period_start
                                                                                           _jalali,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              133
                                                                                                    label="target_perio
                                                                                           d_start_jalali")
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              134         end = validate_jalal
                                                                                           i_date(target_period_end_jal
                                                                                           ali,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              135
                                                                                                  label="target_period_
                                                                                           end_jalali")
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              154     start_day =
                                                                                           jalali_day_number(start)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              155     end_exclusive =
                                                                                           jalali_day_number(end) + 1
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              156     total_days =
                                                                                           jalali_days_between(start,
                                                                                           (end[0], end[1], end[2])) +
                                                                                           1
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              157     if start < history.softw
                                                                                           are_use_start_jalali:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              165              if jalali_day_n
                                                                                           umber(item.effective_jalali)
                                                                                            <= start_day]
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              169
                                                                                           item.share_observation_id,
                                                                                           *item.effective_jalali)),
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              173             if jalali_day_nu
                                                                                           mber(item.effective_jalali)
                                                                                           < end_exclusive)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              180               if start_day
                                                                                           <= jalali_day_number(item.ef
                                                                                           fective_jalali) <
                                                                                           end_exclusive]
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              181     active_at_start =
                                                                                           max(prior, key=lambda item:
                                                                                           jalali_day_number(item.effec
                                                                                           tive_jalali))
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              182     if not series or
                                                                                           series[0].effective_jalali
                                                                                           != active_at_start.effective
                                                                                           _jalali:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              186         segment_start =
                                                                                           max(start_day, jalali_day_nu
                                                                                           mber(item.effective_jalali))
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              187         next_day = (jalali_d
                                                                                           ay_number(series[index +
                                                                                           1].effective_jalali)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              211         used.append((item.sh
                                                                                           are_observation_id,
                                                                                           item.effective_jalali,
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              215
                                                                                           item.share_observation_id,
                                                                                           *item.effective_jalali)),
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              282     if require_period and
                                                                                           binding.period_end_jalali
                                                                                           is None:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              284     if
                                                                                           binding.period_end_jalali
                                                                                           is not None and (
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              285         not isinstance(bindi
                                                                                           ng.period_end_jalali, tuple)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              286         or len(binding.perio
                                                                                           d_end_jalali) != 3
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              287         or any(type(part)
                                                                                           is not int for part in
                                                                                           binding.period_end_jalali)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              288         or not is_valid_jala
                                                                                           li_components(*binding.perio
                                                                                           d_end_jalali)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              303         if period_end is
                                                                                           not None and
                                                                                           fact.end_jalali !=
                                                                                           period_end:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              414     if fact.start_jalali[1]
                                                                                           != fiscal_year_start_month:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              419     start, end =
                                                                                           fact.start_jalali,
                                                                                           fact.end_jalali
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              421     if (start[2] != 1 or
                                                                                           not is_valid_jalali_componen
                                                                                           ts(*start)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              422             or not
                                                                                           _is_jalali_month_end(end)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              461                 identity =
                                                                                           (key, fact.end_jalali)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              468         existing_start = ytd
                                                                                           _period_starts.get(fact.end_
                                                                                           jalali)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              469         if existing_start
                                                                                           is not None and
                                                                                           existing_start !=
                                                                                           fact.start_jalali:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              471         ytd_period_starts[fa
                                                                                           ct.end_jalali] =
                                                                                           fact.start_jalali
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              475         if
                                                                                           fact.start_jalali[1] !=
                                                                                           fiscal_year_start_month:
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              485         values_by_end.setdef
                                                                                           ault(fact.end_jalali, {})
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              487             refs_by_end.setd
                                                                                           efault(fact.end_jalali,
                                                                                           []).append(ForecastInputRef(
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              500
                                                                                             and fact.end_jalali ==
                                                                                           quarter.period_end_jalali
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              501
                                                                                             and fact.start_jalali[2]
                                                                                           == 1
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              502
                                                                                             and ((fact.end_jalali[0]
                                                                                           - fact.start_jalali[0]) * 12
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              503
                                                                                                  + fact.end_jalali[1]
                                                                                           - fact.start_jalali[1] + 1)
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              509         end_values = values_
                                                                                           by_end.setdefault(quarter.pe
                                                                                           riod_end_jalali, {})
D:\winprojects\analyzer\src\forecast\canonical_adapter.py                              517             refs_by_end.setd
                                                                                           efault(quarter.period_end_ja
                                                                                           lali, []).append(
D:\winprojects\analyzer\src\forecast\canonical_queries.py                                1 """Jalali-native
                                                                                           point-in-time reads for
                                                                                           canonical BANK financial
                                                                                           facts."""
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               11 from src.core.jalali import
                                                                                           (
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               12
                                                                                           is_valid_jalali_components,
                                                                                           jalali_date_at_utc_cutoff,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               13     validate_jalali_date,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               30     start_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               31     end_jalali: tuple[int,
                                                                                           int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               58     period_start_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               59     period_end_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               69     effective_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               77
                                                                                           software_use_start_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                               78     cutoff_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              108         cutoff_jalali = jala
                                                                                           li_date_at_utc_cutoff(cutoff
                                                                                           )
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              112         start =
                                                                                           validate_jalali_date((
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              113             start_row.softwa
                                                                                           re_use_start_jalali_year,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              114             start_row.softwa
                                                                                           re_use_start_jalali_month,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              115             start_row.softwa
                                                                                           re_use_start_jalali_day,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              116         ), label="software_u
                                                                                           se_start_jalali")
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              124     if not is_valid_jalali_c
                                                                                           omponents(*cutoff_jalali):
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              135             effective =
                                                                                           validate_jalali_date((
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              136
                                                                                           row.effective_jalali_year,
                                                                                           row.effective_jalali_month,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              137
                                                                                           row.effective_jalali_day,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              138             ), label="share_
                                                                                           effective_jalali")
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              148         if effective >
                                                                                           cutoff_jalali:
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              159
                                                                                           effective_jalali=effective,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              171                 or
                                                                                           parent.effective_jalali != o
                                                                                           bservation.effective_jalali)
                                                                                           :
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              177         by_date.setdefault(o
                                                                                           bservation.effective_jalali,
                                                                                            []).append(observation)
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              202         software_use_start_j
                                                                                           alali=start,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              203
                                                                                           cutoff_jalali=cutoff_jalali,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              204         observations=tuple(s
                                                                                           orted(resolved, key=lambda
                                                                                           item:
                                                                                           item.effective_jalali)),
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              223         start, end =
                                                                                           fact.start_jalali,
                                                                                           fact.end_jalali
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              224         if start[2] != 1 or
                                                                                           not
                                                                                           _is_jalali_month_end(end):
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              249             quarter_start =
                                                                                           fiscal_start if previous is
                                                                                           None else _next_jalali_month
                                                                                           (previous.end_jalali)
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              253                 period_start
                                                                                           _jalali=quarter_start, perio
                                                                                           d_end_jalali=current.end_jal
                                                                                           ali,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              258     return sorted(result,
                                                                                           key=lambda item:
                                                                                           (item.period_end_jalali,
                                                                                           item.metric_id,
                                                                                           item.scenario))
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              271     Period ordering and
                                                                                           identity remain Jalali
                                                                                           components. Publication
                                                                                           time is
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              308             start_jalali=(pe
                                                                                           riod.start_year,
                                                                                           period.start_month,
                                                                                           period.start_day),
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              309             end_jalali=(peri
                                                                                           od.end_year,
                                                                                           period.end_month,
                                                                                           period.end_day),
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              324
                                                                                           dto.start_jalali,
                                                                                           dto.end_jalali, dimensions)
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              335
                                                                                           key=lambda item:
                                                                                           (item.end_jalali,
                                                                                           item.start_jalali,
                                                                                           item.report_type_id,
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              349 def
                                                                                           _is_jalali_month_end(value:
                                                                                           tuple[int, int, int]) ->
                                                                                           bool:
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              351     if not is_valid_jalali_c
                                                                                           omponents(year, month, day):
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              353     max_day = 31 if month
                                                                                           <= 6 else 30 if month <= 11
                                                                                           else 30 if is_valid_jalali_c
                                                                                           omponents(year, 12, 30)
                                                                                           else 29
D:\winprojects\analyzer\src\forecast\canonical_queries.py                              357 def
                                                                                           _next_jalali_month(value:
                                                                                           tuple[int, int, int]) ->
                                                                                           tuple[int, int, int]:
D:\winprojects\analyzer\src\forecast\service.py                                        108         target_period_start_
                                                                                           jalali=(start.year,
                                                                                           start.month, start.day),
D:\winprojects\analyzer\src\forecast\service.py                                        109         target_period_end_ja
                                                                                           lali=(end.year, end.month,
                                                                                           end.day),
D:\winprojects\analyzer\src\forecast\service.py                                        375     canonical_target_period_
                                                                                           start_jalali:
                                                                                           Optional[tuple[int, int,
                                                                                           int]] = None,
D:\winprojects\analyzer\src\forecast\service.py                                        376     canonical_target_period_
                                                                                           end_jalali:
                                                                                           Optional[tuple[int, int,
                                                                                           int]] = None,
D:\winprojects\analyzer\src\forecast\service.py                                        401     and needs an explicit
                                                                                           Jalali share-window start
                                                                                           and end. In the default
D:\winprojects\analyzer\src\forecast\service.py                                        458             target_period_st
                                                                                           art_jalali=canonical_target_
                                                                                           period_start_jalali,
D:\winprojects\analyzer\src\forecast\service.py                                        459             target_period_en
                                                                                           d_jalali=canonical_target_pe
                                                                                           riod_end_jalali,
D:\winprojects\analyzer\src\ingestion\canonical_admission.py                            15 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ingestion\canonical_admission.py                           474         start = validate_jal
                                                                                           ali_date(candidate.period_st
                                                                                           art_jalali, label="period
                                                                                           start")
D:\winprojects\analyzer\src\ingestion\canonical_admission.py                           475         end = validate_jalal
                                                                                           i_date(candidate.period_end_
                                                                                           jalali, label="period end")
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                               20 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              487         start =
                                                                                           validate_jalali_date(start,
                                                                                           label="period start")
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              488         end =
                                                                                           validate_jalali_date(end,
                                                                                           label="period end")
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              490         raise CanonicalWrite
                                                                                           Error("JALALI_DATE_INVALID")
                                                                                            from exc
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              677         # Resolve the
                                                                                           complete twelve-month
                                                                                           Jalali fiscal year
                                                                                           containing
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              686             raise CanonicalW
                                                                                           riteError("JALALI_DATE_INVAL
                                                                                           ID") from exc
D:\winprojects\analyzer\src\ingestion\canonical_writer.py                              902             validate_jalali_
                                                                                           date((value[0], value[1],
                                                                                           day), label="month end")
D:\winprojects\analyzer\src\ingestion\feed_profile_contract.py                         112     if
                                                                                           config.get("calendar") !=
                                                                                           "JALALI":
D:\winprojects\analyzer\src\ingestion\feed_profile_contract.py                         122         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\ingestion\feed_profile_contract.py                         147     if
                                                                                           config.get("calendar") !=
                                                                                           "JALALI":
D:\winprojects\analyzer\src\ingestion\feed_profile_contract.py                         162         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\ingestion\service.py                                        14   - FX rate persistence
                                                                                           from DTOs (ingest_fx_rates)
D:\winprojects\analyzer\src\ingestion\service.py                                        34 from src.ingestion.common.pa
                                                                                           rsing import
                                                                                           parse_jalali_components as
                                                                                           _parse_jalali_components
D:\winprojects\analyzer\src\ingestion\service.py                                        36 from src.core.jalali import
                                                                                           is_valid_jalali_components
D:\winprojects\analyzer\src\ingestion\service.py                                        93     Date policy (same as
                                                                                           market_daily / CHANGE-005 /
                                                                                           CHANGE-006):
D:\winprojects\analyzer\src\ingestion\service.py                                        94     - Prefer
                                                                                           jalali_year/month/day from
                                                                                           source Jalali string (no
                                                                                           calendar conversion).
D:\winprojects\analyzer\src\ingestion\service.py                                        95     - rate_date (Gregorian)
                                                                                           is optional and left NULL
                                                                                           for Jalali-sourced rows.
D:\winprojects\analyzer\src\ingestion\service.py                                        96     - Identity for Jalali
                                                                                           rows: (jalali_year,
                                                                                           jalali_month, jalali_day,
                                                                                           currency_from, currency_to,
                                                                                           rate_type).
D:\winprojects\analyzer\src\ingestion\service.py                                       103     jalali_year:
                                                                                           Optional[int] = None
D:\winprojects\analyzer\src\ingestion\service.py                                       104     jalali_month:
                                                                                           Optional[int] = None
D:\winprojects\analyzer\src\ingestion\service.py                                       105     jalali_day:
                                                                                           Optional[int] = None
D:\winprojects\analyzer\src\ingestion\service.py                                       310 def ingest_fx_rates(
D:\winprojects\analyzer\src\ingestion\service.py                                       344                 elif
                                                                                           "invalid Jalali date" in
                                                                                           message:
D:\winprojects\analyzer\src\ingestion\service.py                                       345                     code =
                                                                                           "INVALID_JALALI_DATE"
D:\winprojects\analyzer\src\ingestion\service.py                                       372             has_any_jalali
                                                                                           = any(v is not None for v
                                                                                           in (item.jalali_year,
                                                                                           item.jalali_month,
                                                                                           item.jalali_day))
D:\winprojects\analyzer\src\ingestion\service.py                                       373             has_full_jalali
                                                                                           = all(v is not None for v
                                                                                           in (item.jalali_year,
                                                                                           item.jalali_month,
                                                                                           item.jalali_day))
D:\winprojects\analyzer\src\ingestion\service.py                                       375                 if
                                                                                           has_any_jalali and not
                                                                                           has_full_jalali:
D:\winprojects\analyzer\src\ingestion\service.py                                       376                     code =
                                                                                           "INCOMPLETE_JALALI_IDENTITY"
D:\winprojects\analyzer\src\ingestion\service.py                                       377                 elif
                                                                                           has_full_jalali:
D:\winprojects\analyzer\src\ingestion\service.py                                       378                     parts =
                                                                                           (item.jalali_year,
                                                                                           item.jalali_month,
                                                                                           item.jalali_day)
D:\winprojects\analyzer\src\ingestion\service.py                                       379                     if
                                                                                           any(type(v) is not int for
                                                                                           v in parts) or not is_valid_
                                                                                           jalali_components(*parts):
D:\winprojects\analyzer\src\ingestion\service.py                                       380
                                                                                           code = "INVALID_JALALI_DATE"
D:\winprojects\analyzer\src\ingestion\service.py                                       396             jy, jm, jd =
                                                                                           (item.jalali_year,
                                                                                           item.jalali_month,
                                                                                           item.jalali_day) if
                                                                                           has_full_jalali else (None,
                                                                                           None, None)
D:\winprojects\analyzer\src\ingestion\service.py                                       397             rdate = None if
                                                                                           has_full_jalali else
                                                                                           item.rate_date
D:\winprojects\analyzer\src\ingestion\service.py                                       415             prepared.append(
                                                                                           FXRate(rate_date=rdate,
                                                                                           jalali_year=jy,
                                                                                           jalali_month=jm,
D:\winprojects\analyzer\src\ingestion\service.py                                       416
                                                                                           jalali_day=jd,
                                                                                           currency_from=c_from,
                                                                                           currency_to=c_to, rate=rate,
D:\winprojects\analyzer\src\ingestion\service.py                                       449     """Facade: XLSX parsing
                                                                                           in fx.adapter; persistence
                                                                                           via ingest_fx_rates."""
D:\winprojects\analyzer\src\ingestion\service.py                                       460         return
                                                                                           ingest_fx_rates(session,
                                                                                           [], source_label=label,
D:\winprojects\analyzer\src\ingestion\service.py                                       464     return
                                                                                           ingest_fx_rates(session,
                                                                                           parsed["inputs"],
                                                                                           source_label=label,
D:\winprojects\analyzer\src\ingestion\service.py                                       470 def
                                                                                           parse_jalali_components(s:
                                                                                           str) -> Optional[Tuple[int,
                                                                                           int, int]]:
D:\winprojects\analyzer\src\ingestion\service.py                                       472     return
                                                                                           _parse_jalali_components(s)
D:\winprojects\analyzer\src\ingestion\share_history.py                                  11 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ingestion\share_history.py                                  31     effective_jalali_date:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\ingestion\share_history.py                                  41     effective_jalali_date:
                                                                                           tuple[int, int, int],
D:\winprojects\analyzer\src\ingestion\share_history.py                                  65         effective = validate
                                                                                           _jalali_date(effective_jalal
                                                                                           i_date,
D:\winprojects\analyzer\src\ingestion\share_history.py                                  66
                                                                                                        label="effectiv
                                                                                           e_jalali_date")
D:\winprojects\analyzer\src\ingestion\share_history.py                                  77
                                                                                           validate_jalali_date((
D:\winprojects\analyzer\src\ingestion\share_history.py                                  78             lifecycle.softwa
                                                                                           re_use_start_jalali_year,
D:\winprojects\analyzer\src\ingestion\share_history.py                                  79             lifecycle.softwa
                                                                                           re_use_start_jalali_month,
D:\winprojects\analyzer\src\ingestion\share_history.py                                  80             lifecycle.softwa
                                                                                           re_use_start_jalali_day,
D:\winprojects\analyzer\src\ingestion\share_history.py                                  81         ), label="software_u
                                                                                           se_start_jalali")
D:\winprojects\analyzer\src\ingestion\share_history.py                                  89         CanonicalShareObserv
                                                                                           ation.effective_jalali_year
                                                                                           == effective[0],
D:\winprojects\analyzer\src\ingestion\share_history.py                                  90         CanonicalShareObserv
                                                                                           ation.effective_jalali_month
                                                                                            == effective[1],
D:\winprojects\analyzer\src\ingestion\share_history.py                                  91         CanonicalShareObserv
                                                                                           ation.effective_jalali_day
                                                                                           == effective[2],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 105                 or (previous
                                                                                           .effective_jalali_year, prev
                                                                                           ious.effective_jalali_month,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 106                     previous
                                                                                           .effective_jalali_day) !=
                                                                                           effective):
D:\winprojects\analyzer\src\ingestion\share_history.py                                 119         effective_jalali_yea
                                                                                           r=effective[0],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 120         effective_jalali_mon
                                                                                           th=effective[1],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 121         effective_jalali_day
                                                                                           =effective[2],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 146         effective_jalali_dat
                                                                                           e=effective,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 156     start_jalali_date:
                                                                                           tuple[int, int, int],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 162         start = validate_jal
                                                                                           ali_date(start_jalali_date,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 163

                                                                                           label="start_jalali_date")
D:\winprojects\analyzer\src\ingestion\share_history.py                                 171         existing = (lifecycl
                                                                                           e.software_use_start_jalali_
                                                                                           year,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 172                     lifecycl
                                                                                           e.software_use_start_jalali_
                                                                                           month,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 173                     lifecycl
                                                                                           e.software_use_start_jalali_
                                                                                           day)
D:\winprojects\analyzer\src\ingestion\share_history.py                                 179         (lifecycle.software_
                                                                                           use_start_jalali_year,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 180          lifecycle.software_
                                                                                           use_start_jalali_month,
D:\winprojects\analyzer\src\ingestion\share_history.py                                 181          lifecycle.software_
                                                                                           use_start_jalali_day) =
                                                                                           start
D:\winprojects\analyzer\src\ingestion\share_history.py                                 185             software_use_sta
                                                                                           rt_jalali_year=start[0],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 186             software_use_sta
                                                                                           rt_jalali_month=start[1],
D:\winprojects\analyzer\src\ingestion\share_history.py                                 187             software_use_sta
                                                                                           rt_jalali_day=start[2],
D:\winprojects\analyzer\src\ingestion\__init__.py                                       24     ingest_fx_rates,
D:\winprojects\analyzer\src\ingestion\__init__.py                                       40     "ingest_fx_rates",
D:\winprojects\analyzer\src\ingestion\common\idempotency.py                              4 - MarketDaily Jalali:
                                                                                           (company_id, jalali_year,
                                                                                           jalali_month, jalali_day)
D:\winprojects\analyzer\src\ingestion\common\idempotency.py                              5 - FXRate Jalali:
                                                                                           (jalali_year, jalali_month,
                                                                                           jalali_day, currency_from,
                                                                                           currency_to, rate_type)
D:\winprojects\analyzer\src\ingestion\common\identity.py                                31         return
                                                                                           q.filter_by(jalali_year=jy,
                                                                                           jalali_month=jm,
                                                                                           jalali_day=jd).one_or_none()
D:\winprojects\analyzer\src\ingestion\common\identity.py                                37 def
                                                                                           find_market_daily_existing(
D:\winprojects\analyzer\src\ingestion\common\identity.py                                49             jalali_year=jy,
D:\winprojects\analyzer\src\ingestion\common\identity.py                                50             jalali_month=jm,
D:\winprojects\analyzer\src\ingestion\common\identity.py                                51             jalali_day=jd,
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                  8 from src.core.jalali import
                                                                                           is_valid_jalali_components
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                 30 def
                                                                                           parse_jalali_components(s:
                                                                                           str) -> Optional[Tuple[int,
                                                                                           int, int]]:
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                 31     """Parse 'YYYY-MM-DD'
                                                                                           or 'YYYY/MM/DD' Jalali text
                                                                                           into (year, month, day).
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                 34     NOT a Jalali→Gregorian
                                                                                           calendar conversion
                                                                                           (CHANGE-005 / CHANGE-006).
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                 44     # Shared Jalali
                                                                                           validation (range, month
                                                                                           length, leap year); no
                                                                                           calendar
D:\winprojects\analyzer\src\ingestion\common\parsing.py                                 46     if not is_valid_jalali_c
                                                                                           omponents(y, m, d):
D:\winprojects\analyzer\src\ingestion\common\__init__.py                                 5     parse_jalali_components,
D:\winprojects\analyzer\src\ingestion\common\__init__.py                                14 from src.ingestion.common.id
                                                                                           entity import
                                                                                           find_fx_existing,
                                                                                           find_market_daily_existing
D:\winprojects\analyzer\src\ingestion\common\__init__.py                                18
                                                                                           "parse_jalali_components",
D:\winprojects\analyzer\src\ingestion\common\__init__.py                                25     "find_market_daily_exist
                                                                                           ing",
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                          15 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                          51 class JalaliPeriod:
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                          73     period: JalaliPeriod |
                                                                                           None
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         104     period_start_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         105     period_end_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         134 def _period(period:
                                                                                           JalaliPeriod | None) ->
                                                                                           tuple[TemporalType,
                                                                                           tuple[int, int, int],
                                                                                           tuple[int, int, int],
                                                                                           DurationBasis | None]:
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         136         raise CandidateValid
                                                                                           ationError("PERIOD_MISSING",
                                                                                            "Explicit temporal type
                                                                                           and Jalali endpoints are
                                                                                           required.")
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         138         start = validate_jal
                                                                                           ali_date(period.start,
                                                                                           label="period start")
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         139         end = validate_jalal
                                                                                           i_date(period.end,
                                                                                           label="period end")
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         141         raise CandidateValid
                                                                                           ationError("JALALI_DATE_INVA
                                                                                           LID", str(exc)) from exc
D:\winprojects\analyzer\src\ingestion\excel\canonical_input.py                         294
                                                                                           period_start_jalali=start,
                                                                                           period_end_jalali=end,
                                                                                           duration_basis=basis,
                                                                                           dimensions=dimensions,
D:\winprojects\analyzer\src\ingestion\excel\catalog_mapping.py                          18     JalaliPeriod,
D:\winprojects\analyzer\src\ingestion\excel\catalog_mapping.py                          69     period: JalaliPeriod,
D:\winprojects\analyzer\src\ingestion\excel\catalog_mapping.py                          85     if not
                                                                                           isinstance(period,
                                                                                           JalaliPeriod) or
                                                                                           period.temporal_type is
                                                                                           None:
D:\winprojects\analyzer\src\ingestion\excel\period_assignment.py                        15 from src.ingestion.excel.can
                                                                                           onical_input import
                                                                                           CanonicalInputSpec,
                                                                                           JalaliPeriod
D:\winprojects\analyzer\src\ingestion\excel\period_assignment.py                        38     period: JalaliPeriod
D:\winprojects\analyzer\src\ingestion\excel\period_assignment.py                        47     period: JalaliPeriod
D:\winprojects\analyzer\src\ingestion\excel\period_assignment.py                        99         if not
                                                                                           isinstance(group.period,
                                                                                           JalaliPeriod) or
                                                                                           group.period.temporal_type
                                                                                           is None or
                                                                                           group.period.start is None
                                                                                           or group.period.end is None:
D:\winprojects\analyzer\src\ingestion\excel\period_assignment.py                       100             raise PeriodAssi
                                                                                           gnmentError("PERIOD_GROUP_PE
                                                                                           RIOD_INVALID", f"Group
                                                                                           {group.group_id} requires
                                                                                           an explicit JalaliPeriod.")
D:\winprojects\analyzer\src\ingestion\fx\adapter.py                                      8 from src.ingestion.common.pa
                                                                                           rsing import
                                                                                           parse_jalali_components,
                                                                                           to_decimal
D:\winprojects\analyzer\src\ingestion\fx\adapter.py                                     65                 comp = parse
                                                                                           _jalali_components(str(date)
                                                                                           .strip()) if date is not
                                                                                           None else None
D:\winprojects\analyzer\src\ingestion\fx\adapter.py                                     70                     errors.a
                                                                                           ppend(f"{ws.title}!row
                                                                                           {row_idx}: invalid Jalali
                                                                                           date {date!r}")
D:\winprojects\analyzer\src\ingestion\fx\adapter.py                                     89
                                                                                           jalali_year=comp[0],
                                                                                           jalali_month=comp[1],
                                                                                           jalali_day=comp[2],
                                                                                           source=label))
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   11 from src.ingestion.service
                                                                                           import FxIngestionResult,
                                                                                           FxRateInput, ingest_fx_rates
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   23     """Adapter + core: XLSX
                                                                                           → FxRateInput[] →
                                                                                           fx_rates."""
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   31     return
                                                                                           ingest_fx_rates(session,
                                                                                           inputs, source_label=label)
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   56         return
                                                                                           ingest_fx_rates(
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   80     return ingest_fx_rates(
D:\winprojects\analyzer\src\ingestion\fx\ingestion.py                                   92     "FxRateInput",
                                                                                           "FxIngestionResult",
                                                                                           "ingest_fx_rates",
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   22     has_jalali = (
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   23         item.jalali_year is
                                                                                           not None
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   24         and
                                                                                           item.jalali_month is not
                                                                                           None
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   25         and item.jalali_day
                                                                                           is not None
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   27     if not has_jalali and
                                                                                           item.rate_date is None:
D:\winprojects\analyzer\src\ingestion\fx\validator.py                                   28         return "need jalali
                                                                                           components or rate_date"
D:\winprojects\analyzer\src\ingestion\fx\__init__.py                                     5     ingest_fx_rates,
                                                                                           ingest_fx_xlsx,
                                                                                           ingest_fx_xlsx_for_profile,
D:\winprojects\analyzer\src\ingestion\fx\__init__.py                                     9     "load_fx_xlsx_inputs",
                                                                                           "ingest_fx_rates",
                                                                                           "ingest_fx_xlsx",
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 13     parse_jalali_components,
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 21     jalali_year: int
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 22     jalali_month: int
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 23     jalali_day: int
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 34     source_jalali_date:
                                                                                           Optional[str] = None
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 97             components = par
                                                                                           se_jalali_components(jdate_r
                                                                                           aw)
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                 99
                                                                                           result.errors.append(f"line
                                                                                           {line_no}: invalid Jalali
                                                                                           date {jdate_raw!r}")
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                136
                                                                                           jalali_year=jy,
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                137
                                                                                           jalali_month=jm,
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                138
                                                                                           jalali_day=jd,
D:\winprojects\analyzer\src\ingestion\market\adapter.py                                150                     source_j
                                                                                           alali_date=jdate_raw,
D:\winprojects\analyzer\src\ingestion\market\correction.py                              34     "source_jalali_date",
                                                                                           "source_ticker",
                                                                                           "source_name", "source",
D:\winprojects\analyzer\src\ingestion\market\correction.py                              66 def correct_market_daily(
D:\winprojects\analyzer\src\ingestion\market\correction.py                             111             max_length =
                                                                                           {"source_jalali_date": 20,
                                                                                           "source_ticker": 100,
D:\winprojects\analyzer\src\ingestion\market\correction.py                             137                  " FROM
                                                                                           market_daily m WHERE m.marke
                                                                                           t_data_id=:market_data_id"),
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                                1 """Atomic MarketDaily
                                                                                           persistence for the
                                                                                           approved Jalali CSV
                                                                                           contract."""
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                               10 from src.core.jalali import
                                                                                           is_valid_jalali_components
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                               15 from src.ingestion.common.id
                                                                                           entity import
                                                                                           find_market_daily_existing
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                               83         elif "invalid
                                                                                           Jalali date" in message:
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                               84             code =
                                                                                           "INVALID_JALALI_DATE"
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              146                 key =
                                                                                           (row.ticker,
                                                                                           row.jalali_year,
                                                                                           row.jalali_month,
                                                                                           row.jalali_day)
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              154                         or
                                                                                           (row.source_jalali_date is
                                                                                           None or
                                                                                           len(row.source_jalali_date)
                                                                                           > 20)
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              155                         or
                                                                                           not is_valid_jalali_componen
                                                                                           ts(row.jalali_year,
                                                                                           row.jalali_month,
                                                                                           row.jalali_day)
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              197                 existing = f
                                                                                           ind_market_daily_existing(se
                                                                                           ssion, company_id=company.co
                                                                                           mpany_id,
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              198
                                                                                           jy=row.jalali_year,
                                                                                           jm=row.jalali_month,
                                                                                           jd=row.jalali_day)
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              204                     jalali_y
                                                                                           ear=row.jalali_year, jalali_
                                                                                           month=row.jalali_month,
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              205
                                                                                           jalali_day=row.jalali_day,
D:\winprojects\analyzer\src\ingestion\market\ingestion.py                              209                     source_j
                                                                                           alali_date=row.source_jalali
                                                                                           _date,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 10 from src.core.jalali import
                                                                                           JalaliDate,
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 16     """A selected daily
                                                                                           price with its original
                                                                                           Jalali date and source."""
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 21     source_jalali_date:
                                                                                           JalaliDate
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 32     derived. The date is
                                                                                           the original Jalali date;
                                                                                           no Gregorian conversion is
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 38     jalali_date: JalaliDate
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 50 def _validate_jalali_date(va
                                                                                           lue: object, *, label: str)
                                                                                           -> JalaliDate:
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 51     """Validate via the
                                                                                           shared Stage 8 / ingestion
                                                                                           Jalali contract."""
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 52     return
                                                                                           validate_jalali_date(value,
                                                                                           label=label)
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 58     as_of_jalali_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 60     """Return the latest
                                                                                           usable company price on or
                                                                                           before a Jalali date.
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 63     the requested date.
                                                                                           Invalid request dates raise
                                                                                           ``ValueError``. Jalali
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 66     as its fallback. If
                                                                                           duplicate eligible rows
                                                                                           share the newest Jalali
                                                                                           date,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 68     company and Jalali date.
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 70     as_of = _validate_jalali
                                                                                           _date(as_of_jalali_date,
                                                                                           label="as_of_jalali_date")
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 77
                                                                                           MarketDaily.jalali_year >=
                                                                                           1,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 78             MarketDaily.jala
                                                                                           li_month.between(1, 12),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 79             MarketDaily.jala
                                                                                           li_day.between(1, 31),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 81
                                                                                           MarketDaily.jalali_year <
                                                                                           year,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 82                 and_(MarketD
                                                                                           aily.jalali_year == year,
                                                                                           MarketDaily.jalali_month <
                                                                                           month),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 84
                                                                                           MarketDaily.jalali_year ==
                                                                                           year,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 85
                                                                                           MarketDaily.jalali_month ==
                                                                                           month,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 86
                                                                                           MarketDaily.jalali_day <=
                                                                                           day,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 92             MarketDaily.jala
                                                                                           li_year.desc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 93             MarketDaily.jala
                                                                                           li_month.desc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                 94             MarketDaily.jala
                                                                                           li_day.desc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                100         stored_date =
                                                                                           (row.jalali_year,
                                                                                           row.jalali_month,
                                                                                           row.jalali_day)
D:\winprojects\analyzer\src\ingestion\market\queries.py                                101         if _is_valid_stored_
                                                                                           jalali_date(stored_date):
D:\winprojects\analyzer\src\ingestion\market\queries.py                                108
                                                                                           selected.jalali_year,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                109
                                                                                           selected.jalali_month,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                110         selected.jalali_day,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                114         if
                                                                                           (row.jalali_year,
                                                                                           row.jalali_month,
                                                                                           row.jalali_day) ==
                                                                                           selected_date
D:\winprojects\analyzer\src\ingestion\market\queries.py                                119
                                                                                           f"company_id={company_id}, j
                                                                                           alali_date={selected_date!r}
                                                                                           "
D:\winprojects\analyzer\src\ingestion\market\queries.py                                133         source_jalali_date=s
                                                                                           elected_date,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                142     as_of_jalali_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                144     """Return every
                                                                                           persisted daily row on or
                                                                                           before a Jalali date,
                                                                                           oldest first.
D:\winprojects\analyzer\src\ingestion\market\queries.py                                149     uses the same numeric
                                                                                           Jalali comparison as ``selec
                                                                                           t_market_price_as_of``,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                150     so rows dated after
                                                                                           ``as_of_jalali_date`` never
                                                                                           appear in the result.
D:\winprojects\analyzer\src\ingestion\market\queries.py                                152     * Rows without a
                                                                                           complete, valid stored
                                                                                           Jalali date (for example
                                                                                           legacy
D:\winprojects\analyzer\src\ingestion\market\queries.py                                157     * Two rows sharing one
                                                                                           company and Jalali date
                                                                                           make the series ambiguous
                                                                                           and
D:\winprojects\analyzer\src\ingestion\market\queries.py                                159       company and Jalali
                                                                                           date); no row is silently
                                                                                           preferred.
D:\winprojects\analyzer\src\ingestion\market\queries.py                                160     * Ordering is
                                                                                           deterministic: Jalali year,
                                                                                           month, day ascending, then
D:\winprojects\analyzer\src\ingestion\market\queries.py                                163     as_of = _validate_jalali
                                                                                           _date(as_of_jalali_date,
                                                                                           label="as_of_jalali_date")
D:\winprojects\analyzer\src\ingestion\market\queries.py                                169
                                                                                           MarketDaily.jalali_year >=
                                                                                           1,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                170             MarketDaily.jala
                                                                                           li_month.between(1, 12),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                171             MarketDaily.jala
                                                                                           li_day.between(1, 31),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                172
                                                                                           _jalali_on_or_before(as_of),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                175             MarketDaily.jala
                                                                                           li_year.asc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                176             MarketDaily.jala
                                                                                           li_month.asc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                177             MarketDaily.jala
                                                                                           li_day.asc(),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                185         stored_date =
                                                                                           (row.jalali_year,
                                                                                           row.jalali_month,
                                                                                           row.jalali_day)
D:\winprojects\analyzer\src\ingestion\market\queries.py                                186         if not _is_valid_sto
                                                                                           red_jalali_date(stored_date)
                                                                                           :
D:\winprojects\analyzer\src\ingestion\market\queries.py                                191
                                                                                           f"company_id={company_id},
                                                                                           jalali_date={stored_date!r}"
D:\winprojects\analyzer\src\ingestion\market\queries.py                                198
                                                                                           jalali_date=stored_date,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                213 def
                                                                                           _jalali_on_or_before(as_of:
                                                                                           JalaliDate):
D:\winprojects\analyzer\src\ingestion\market\queries.py                                214     """SQL predicate:
                                                                                           stored Jalali components <=
                                                                                           ``as_of`` (numeric, no
                                                                                           conversion)."""
D:\winprojects\analyzer\src\ingestion\market\queries.py                                217
                                                                                           MarketDaily.jalali_year <
                                                                                           year,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                218         and_(MarketDaily.jal
                                                                                           ali_year == year,
                                                                                           MarketDaily.jalali_month <
                                                                                           month),
D:\winprojects\analyzer\src\ingestion\market\queries.py                                220
                                                                                           MarketDaily.jalali_year ==
                                                                                           year,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                221
                                                                                           MarketDaily.jalali_month ==
                                                                                           month,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                222
                                                                                           MarketDaily.jalali_day <=
                                                                                           day,
D:\winprojects\analyzer\src\ingestion\market\queries.py                                227 def _is_valid_stored_jalali_
                                                                                           date(value: object) -> bool:
D:\winprojects\analyzer\src\ingestion\market\queries.py                                230         _validate_jalali_dat
                                                                                           e(value,
                                                                                           label="stored_jalali_date")
D:\winprojects\analyzer\src\ingestion\market\__init__.py                                 5 from src.ingestion.market.co
                                                                                           rrection import
                                                                                           MarketCorrectionAuthorizer,
                                                                                           correct_market_daily
D:\winprojects\analyzer\src\ingestion\market\__init__.py                                14     "correct_market_daily",
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    10 from src.core.jalali import
                                                                                           is_valid_jalali_components
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    31     period_end_jalali:
                                                                                           tuple[int, int, int]
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    49         identity =
                                                                                           (binding.metric_id,
                                                                                           binding.period_end_jalali,
                                                                                           binding.dimensions)
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    68     period_end_jalali:
                                                                                           tuple[int, int, int],
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    79     if (not isinstance(perio
                                                                                           d_end_jalali, tuple) or
                                                                                           len(period_end_jalali) != 3
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    80             or
                                                                                           any(type(part) is not int
                                                                                           for part in
                                                                                           period_end_jalali)
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    81             or not is_valid_
                                                                                           jalali_components(*period_en
                                                                                           d_jalali)):
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    83     if any(binding.period_en
                                                                                           d_jalali !=
                                                                                           period_end_jalali
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                    95             periodic_facts,
                                                                                           binding, period_end=binding.
                                                                                           period_end_jalali,
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                   130         period_end_jalali=pe
                                                                                           riod_end_jalali,
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                   143     period_end_jalali:
                                                                                           tuple[int, int, int],
D:\winprojects\analyzer\src\kpi\canonical_adapter.py                                   169         period_end_jalali=pe
                                                                                           riod_end_jalali,
D:\winprojects\analyzer\src\market\engine.py                                             5 from src.core.jalali import
                                                                                           JalaliDate,
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\market\engine.py                                            57         as_of_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\market\engine.py                                            66         # insufficient. No
                                                                                           Gregorian datetime is built
                                                                                           from Jalali components.
D:\winprojects\analyzer\src\market\engine.py                                            67         as_of_date = validat
                                                                                           e_jalali_date(as_of_date,
                                                                                           label="as_of_date")
D:\winprojects\analyzer\src\market\engine.py                                            93
                                                                                           "calendar": "JALALI",
D:\winprojects\analyzer\src\market\engine.py                                            94
                                                                                           "as_of_jalali_date":
                                                                                           as_of_date,
D:\winprojects\analyzer\src\market\engine.py                                           187                 "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\market\engine.py                                           188
                                                                                           "as_of_jalali_date":
                                                                                           as_of_date,
D:\winprojects\analyzer\src\market\engine.py                                           189                 "latest_obse
                                                                                           rvation_jalali_date":
                                                                                           rows[-1]["jalali_date"],
D:\winprojects\analyzer\src\market\engine.py                                           199         as_of_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\market\engine.py                                           200         close_prices:
                                                                                           Sequence[Tuple[JalaliDate,
                                                                                           float]],
D:\winprojects\analyzer\src\market\engine.py                                           207         ``close_prices``
                                                                                           must be dated
                                                                                           ``(jalali_date, close)``
                                                                                           pairs. A bare
D:\winprojects\analyzer\src\market\engine.py                                           215                 raise
                                                                                           ValueError("close_prices
                                                                                           items must be (jalali_date,
                                                                                           close) pairs")
D:\winprojects\analyzer\src\market\engine.py                                           216             jalali_date,
                                                                                           price = item
D:\winprojects\analyzer\src\market\engine.py                                           219
                                                                                           "jalali_date": jalali_date,
D:\winprojects\analyzer\src\market\engine.py                                           237         as_of_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\market\engine.py                                           242         """Validate, cut
                                                                                           off and order observation
                                                                                           rows by native Jalali date.
D:\winprojects\analyzer\src\market\engine.py                                           244         * Every row must
                                                                                           carry a valid
                                                                                           ``jalali_date`` tuple; a
                                                                                           missing or
D:\winprojects\analyzer\src\market\engine.py                                           248           ``jalali_date <=
                                                                                           as_of_date`` are kept,
                                                                                           later rows are excluded.
D:\winprojects\analyzer\src\market\engine.py                                           249         * Two retained rows
                                                                                           sharing one Jalali date
                                                                                           raise ``ValueError``;
                                                                                           nothing
D:\winprojects\analyzer\src\market\engine.py                                           251         * The result is
                                                                                           sorted ascending by Jalali
                                                                                           date only; dates are unique,
D:\winprojects\analyzer\src\market\engine.py                                           254         as_of = validate_jal
                                                                                           ali_date(as_of_date,
                                                                                           label="as_of_date")
D:\winprojects\analyzer\src\market\engine.py                                           263
                                                                                           "contract uses only
                                                                                           'jalali_date' (year, month,
                                                                                           day)"
D:\winprojects\analyzer\src\market\engine.py                                           265             if
                                                                                           "jalali_date" not in row:
D:\winprojects\analyzer\src\market\engine.py                                           266                 raise ValueE
                                                                                           rror(f"{label}[{index}] is
                                                                                           missing 'jalali_date'")
D:\winprojects\analyzer\src\market\engine.py                                           267             jalali_date =
                                                                                           validate_jalali_date(
D:\winprojects\analyzer\src\market\engine.py                                           268
                                                                                           row["jalali_date"], label=f"
                                                                                           {label}[{index}].jalali_date
                                                                                           "
D:\winprojects\analyzer\src\market\engine.py                                           270             if
                                                                                           point_in_time and
                                                                                           jalali_date > as_of:
D:\winprojects\analyzer\src\market\engine.py                                           272             if jalali_date
                                                                                           in seen:
D:\winprojects\analyzer\src\market\engine.py                                           274
                                                                                           f"duplicate observations in
                                                                                           {label} for
                                                                                           jalali_date={jalali_date!r}"
D:\winprojects\analyzer\src\market\engine.py                                           276
                                                                                           seen.add(jalali_date)
D:\winprojects\analyzer\src\market\engine.py                                           277
                                                                                           rows.append(dict(row,
                                                                                           jalali_date=jalali_date))
D:\winprojects\analyzer\src\market\engine.py                                           278         return sorted(rows,
                                                                                           key=lambda r:
                                                                                           r["jalali_date"])
D:\winprojects\analyzer\src\market\engine.py                                           466         as_of_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\market\engine.py                                           491     def
                                                                                           _market_regime(benchmark:
                                                                                           Optional[Sequence[Dict[str,
                                                                                           Any]]], as_of_date:
                                                                                           JalaliDate) -> str:
D:\winprojects\analyzer\src\market\schema.py                                             6 from src.core.jalali import
                                                                                           JalaliDate
D:\winprojects\analyzer\src\market\schema.py                                            31     # Jalali (year, month,
                                                                                           day) market as-of date;
                                                                                           never a Gregorian datetime.
D:\winprojects\analyzer\src\market\schema.py                                            33     as_of_date: JalaliDate
D:\winprojects\analyzer\src\market\service.py                                            1 """Database-to-engine
                                                                                           boundary for Stage 8
                                                                                           (Jalali-native market
                                                                                           analysis).
D:\winprojects\analyzer\src\market\service.py                                           14 from src.core.jalali import
                                                                                           JalaliDate
D:\winprojects\analyzer\src\market\service.py                                           29     source values stay
                                                                                           ``None``. ``jalali_date``
                                                                                           is the stored source date
D:\winprojects\analyzer\src\market\service.py                                           36             "jalali_date":
                                                                                           obs.jalali_date,
D:\winprojects\analyzer\src\market\service.py                                           51 def
                                                                                           analyze_market_as_of_jalali(
D:\winprojects\analyzer\src\market\service.py                                           54     as_of_jalali_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\market\service.py                                           59     """Run Stage 8 for one
                                                                                           company from persisted
                                                                                           history on or before a
                                                                                           Jalali date.
D:\winprojects\analyzer\src\market\service.py                                           62     rows (``jalali_date``
                                                                                           plus price fields); no
                                                                                           benchmark source exists in
                                                                                           the
D:\winprojects\analyzer\src\market\service.py                                           68     history = select_market_
                                                                                           history_as_of(session,
                                                                                           company_id,
                                                                                           as_of_jalali_date)
D:\winprojects\analyzer\src\market\service.py                                           77         as_of_jalali_date,
D:\winprojects\analyzer\src\migrations\historical_v1_v8_schema.py                       12     "CREATE TABLE fx_rates
                                                                                           (\n\tfx_rate_id INTEGER NOT
                                                                                           NULL, \n\trate_date DATE,
                                                                                           \n\tjalali_year INTEGER,
                                                                                           \n\tjalali_month INTEGER,
                                                                                           \n\tjalali_day INTEGER,
                                                                                           \n\tcurrency_from
                                                                                           VARCHAR(10) NOT NULL,
                                                                                           \n\tcurrency_to VARCHAR(10)
                                                                                           NOT NULL, \n\trate
                                                                                           NUMERIC(18, 4) NOT NULL,
                                                                                           \n\trate_type VARCHAR(30)
                                                                                           NOT NULL, \n\tsource
                                                                                           VARCHAR(100), \n\tPRIMARY
                                                                                           KEY (fx_rate_id),
                                                                                           \n\tCONSTRAINT uq_fx_rate
                                                                                           UNIQUE (rate_date,
                                                                                           currency_from, currency_to,
                                                                                           rate_type), \n\tCONSTRAINT
                                                                                           chk_fx_rate_type CHECK
                                                                                           (rate_type IN ('FREE_MARKET'
                                                                                           ,'OPERATIONAL','OFFICIAL','E
                                                                                           STIMATED','MANUAL_OPERATOR')
                                                                                           ), \n\tCONSTRAINT
                                                                                           chk_fx_jalali_month CHECK
                                                                                           (jalali_month IS NULL OR
                                                                                           (jalali_month >= 1 AND
                                                                                           jalali_month <= 12)),
                                                                                           \n\tCONSTRAINT
                                                                                           chk_fx_jalali_day CHECK
                                                                                           (jalali_day IS NULL OR
                                                                                           (jalali_day >= 1 AND
                                                                                           jalali_day <= 31))\n)",
D:\winprojects\analyzer\src\migrations\historical_v1_v8_schema.py                       17     'CREATE TABLE
                                                                                           market_daily
                                                                                           (\n\tmarket_data_id INTEGER
                                                                                           NOT NULL, \n\tcompany_id
                                                                                           INTEGER NOT NULL,
                                                                                           \n\ttrade_date DATE,
                                                                                           \n\tjalali_year INTEGER,
                                                                                           \n\tjalali_month INTEGER,
                                                                                           \n\tjalali_day INTEGER,
                                                                                           \n\topen_price NUMERIC(18,
                                                                                           2), \n\thigh_price
                                                                                           NUMERIC(18, 2),
                                                                                           \n\tlow_price NUMERIC(18,
                                                                                           2), \n\tclose_price
                                                                                           NUMERIC(18, 2),
                                                                                           \n\tadjusted_close
                                                                                           NUMERIC(18, 2), \n\tvolume
                                                                                           INTEGER, \n\tvalue
                                                                                           NUMERIC(24, 2),
                                                                                           \n\ttrade_count INTEGER,
                                                                                           \n\tsource VARCHAR(100),
                                                                                           \n\tPRIMARY KEY
                                                                                           (market_data_id),
                                                                                           \n\tCONSTRAINT
                                                                                           uq_company_trade_date
                                                                                           UNIQUE (company_id,
                                                                                           trade_date), \n\tCONSTRAINT
                                                                                           chk_jalali_month CHECK
                                                                                           (jalali_month IS NULL OR
                                                                                           (jalali_month >= 1 AND
                                                                                           jalali_month <= 12)),
                                                                                           \n\tCONSTRAINT
                                                                                           chk_jalali_day CHECK
                                                                                           (jalali_day IS NULL OR
                                                                                           (jalali_day >= 1 AND
                                                                                           jalali_day <= 31)),
                                                                                           \n\tFOREIGN KEY(company_id)
                                                                                           REFERENCES companies
                                                                                           (company_id)\n)',
D:\winprojects\analyzer\src\migrations\runner.py                                       101
                                                                                           "market_daily_corrections",
                                                                                           "application_users",
                                                                                           "application_sessions",
D:\winprojects\analyzer\src\migrations\runner.py                                       163 def _apply_market_daily_jala
                                                                                           li_components(engine:
                                                                                           Engine) -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                       164     """CHANGE-005: additive
                                                                                           Jalali components for
                                                                                           cross-year same-month
                                                                                           analysis.
D:\winprojects\analyzer\src\migrations\runner.py                                       166     Safe on legacy DBs that
                                                                                           do not yet have
                                                                                           market_daily (no-op).
D:\winprojects\analyzer\src\migrations\runner.py                                       168     _add_column_if_missing(e
                                                                                           ngine, "market_daily",
                                                                                           "jalali_year", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       169     _add_column_if_missing(e
                                                                                           ngine, "market_daily",
                                                                                           "jalali_month", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       170     _add_column_if_missing(e
                                                                                           ngine, "market_daily",
                                                                                           "jalali_day", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       173 def _apply_fx_rates_jalali_c
                                                                                           omponents(engine: Engine)
                                                                                           -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                       174     """CHANGE-006: same
                                                                                           Jalali date policy as
                                                                                           market_daily for fx_rates.
D:\winprojects\analyzer\src\migrations\runner.py                                       176     Additive
                                                                                           jalali_year/month/day.
                                                                                           rate_date remains for
                                                                                           Gregorian-oriented rows;
D:\winprojects\analyzer\src\migrations\runner.py                                       177     Jalali-sourced FX
                                                                                           leaves rate_date NULL (no
                                                                                           calendar conversion).
D:\winprojects\analyzer\src\migrations\runner.py                                       179     _add_column_if_missing(e
                                                                                           ngine, "fx_rates",
                                                                                           "jalali_year", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       180     _add_column_if_missing(e
                                                                                           ngine, "fx_rates",
                                                                                           "jalali_month", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       181     _add_column_if_missing(e
                                                                                           ngine, "fx_rates",
                                                                                           "jalali_day", "INTEGER")
D:\winprojects\analyzer\src\migrations\runner.py                                       398 def _apply_canonical_jalali_
                                                                                           excel_schema(engine:
                                                                                           Engine) -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                       450     if table_name not in
                                                                                           {"fx_rates",
                                                                                           "fx_conversion_rules"}:
D:\winprojects\analyzer\src\migrations\runner.py                                       495     """CHANGE-010:
                                                                                           EXCHANGE_CENTER, Jalali
                                                                                           natural keys, and approval
                                                                                           scopes."""
D:\winprojects\analyzer\src\migrations\runner.py                                       499     required =
                                                                                           {"market_daily",
                                                                                           "fx_rates",
                                                                                           "fx_conversion_rules",
                                                                                           "canonical_approvals",
                                                                                           "canonical_fact_provenance"}
D:\winprojects\analyzer\src\migrations\runner.py                                       505             "SELECT
                                                                                           COUNT(*) FROM (SELECT
                                                                                           company_id, jalali_year,
                                                                                           jalali_month, jalali_day "
D:\winprojects\analyzer\src\migrations\runner.py                                       506             "FROM
                                                                                           market_daily WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL "
D:\winprojects\analyzer\src\migrations\runner.py                                       507             "GROUP BY
                                                                                           company_id, jalali_year,
                                                                                           jalali_month, jalali_day
                                                                                           HAVING COUNT(*) > 1)"
D:\winprojects\analyzer\src\migrations\runner.py                                       510             "SELECT
                                                                                           COUNT(*) FROM (SELECT
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day, currency_from,
                                                                                           currency_to, rate_type "
D:\winprojects\analyzer\src\migrations\runner.py                                       511             "FROM fx_rates
                                                                                           WHERE jalali_year IS NOT
                                                                                           NULL AND jalali_month IS
                                                                                           NOT NULL AND jalali_day IS
                                                                                           NOT NULL "
D:\winprojects\analyzer\src\migrations\runner.py                                       512             "GROUP BY
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day, currency_from,
                                                                                           currency_to, rate_type
                                                                                           HAVING COUNT(*) > 1)"
D:\winprojects\analyzer\src\migrations\runner.py                                       515             raise
                                                                                           RuntimeError("Cannot
                                                                                           enforce Jalali uniqueness:
                                                                                           duplicate MarketDaily or FX
                                                                                           natural keys exist.")
D:\winprojects\analyzer\src\migrations\runner.py                                       516         for table_name in
                                                                                           ("market_daily",
                                                                                           "fx_rates"):
D:\winprojects\analyzer\src\migrations\runner.py                                       519
                                                                                           "(jalali_year IS NOT NULL
                                                                                           OR jalali_month IS NOT NULL
                                                                                           OR jalali_day IS NOT NULL)
                                                                                           AND "
D:\winprojects\analyzer\src\migrations\runner.py                                       520
                                                                                           "(jalali_year IS NULL OR
                                                                                           jalali_month IS NULL OR
                                                                                           jalali_day IS NULL)"
D:\winprojects\analyzer\src\migrations\runner.py                                       523                 raise
                                                                                           RuntimeError(f"Cannot
                                                                                           enforce Jalali identity
                                                                                           completeness: partial date
                                                                                           exists in {table_name}.")
D:\winprojects\analyzer\src\migrations\runner.py                                       525         _sqlite_rebuild_rate
                                                                                           _type_check(connection,
                                                                                           "fx_rates")
D:\winprojects\analyzer\src\migrations\runner.py                                       535             "CREATE UNIQUE
                                                                                           INDEX IF NOT EXISTS uq_marke
                                                                                           t_daily_jalali_identity "
D:\winprojects\analyzer\src\migrations\runner.py                                       536             "ON
                                                                                           market_daily(company_id,
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day) "
D:\winprojects\analyzer\src\migrations\runner.py                                       537             "WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL"
D:\winprojects\analyzer\src\migrations\runner.py                                       540             "CREATE UNIQUE
                                                                                           INDEX IF NOT EXISTS
                                                                                           uq_fx_jalali_identity "
D:\winprojects\analyzer\src\migrations\runner.py                                       541             "ON
                                                                                           fx_rates(jalali_year,
                                                                                           jalali_month, jalali_day,
                                                                                           currency_from, currency_to,
                                                                                           rate_type) "
D:\winprojects\analyzer\src\migrations\runner.py                                       542             "WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL"
D:\winprojects\analyzer\src\migrations\runner.py                                       544         for table_name,
                                                                                           prefix in (("market_daily",
                                                                                           "market"), ("fx_rates",
                                                                                           "fx")):
D:\winprojects\analyzer\src\migrations\runner.py                                       546                 trigger = f"
                                                                                           trg_{prefix}_jalali_identity
                                                                                           _{operation.lower()}_complet
                                                                                           e"
D:\winprojects\analyzer\src\migrations\runner.py                                       549                     "WHEN
                                                                                           (NEW.jalali_year IS NULL
                                                                                           AND (NEW.jalali_month IS
                                                                                           NOT NULL OR NEW.jalali_day
                                                                                           IS NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                       550                     "OR
                                                                                           (NEW.jalali_month IS NULL
                                                                                           AND (NEW.jalali_year IS NOT
                                                                                           NULL OR NEW.jalali_day IS
                                                                                           NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                       551                     "OR
                                                                                           (NEW.jalali_day IS NULL AND
                                                                                           (NEW.jalali_year IS NOT
                                                                                           NULL OR NEW.jalali_month IS
                                                                                           NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                       552                     "BEGIN
                                                                                           SELECT RAISE(ABORT, 'JALALI_
                                                                                           IDENTITY_INCOMPLETE'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                       588             "AND
                                                                                           (NEW.effective_jalali_year
                                                                                           > lifecycle.software_use_sta
                                                                                           rt_jalali_year OR "
D:\winprojects\analyzer\src\migrations\runner.py                                       589
                                                                                           "(NEW.effective_jalali_year
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_year AND "
D:\winprojects\analyzer\src\migrations\runner.py                                       590
                                                                                           "NEW.effective_jalali_month
                                                                                           > lifecycle.software_use_sta
                                                                                           rt_jalali_month) OR "
D:\winprojects\analyzer\src\migrations\runner.py                                       591
                                                                                           "(NEW.effective_jalali_year
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_year AND "
D:\winprojects\analyzer\src\migrations\runner.py                                       592
                                                                                           "NEW.effective_jalali_month
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_month AND "
D:\winprojects\analyzer\src\migrations\runner.py                                       593
                                                                                           "NEW.effective_jalali_day
                                                                                           >= lifecycle.software_use_st
                                                                                           art_jalali_day))) "
D:\winprojects\analyzer\src\migrations\runner.py                                       603             "AND previous.ef
                                                                                           fective_jalali_year =
                                                                                           NEW.effective_jalali_year "
D:\winprojects\analyzer\src\migrations\runner.py                                       604             "AND previous.ef
                                                                                           fective_jalali_month =
                                                                                           NEW.effective_jalali_month "
D:\winprojects\analyzer\src\migrations\runner.py                                       605             "AND previous.ef
                                                                                           fective_jalali_day =
                                                                                           NEW.effective_jalali_day)
                                                                                           OR "
D:\winprojects\analyzer\src\migrations\runner.py                                      1242 _JALALI_LEAP_REMAINDERS =
                                                                                           "1,5,9,13,17,22,26,30"
D:\winprojects\analyzer\src\migrations\runner.py                                      1245 def _sqlite_jalali_date_vali
                                                                                           d(year: str, month: str,
                                                                                           day: str) -> str:
D:\winprojects\analyzer\src\migrations\runner.py                                      1247     leap = f"(({year} % 33)
                                                                                           IN ({_JALALI_LEAP_REMAINDERS
                                                                                           }))"
D:\winprojects\analyzer\src\migrations\runner.py                                      1260 def _apply_valid_jalali_and_
                                                                                           derived_input_guards(engine:
                                                                                            Engine) -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                      1261     """CHANGE-012: enforce
                                                                                           source-input uniqueness and
                                                                                           real Jalali dates in
                                                                                           SQLite."""
D:\winprojects\analyzer\src\migrations\runner.py                                      1269         "market_daily":
                                                                                           {"jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"},
D:\winprojects\analyzer\src\migrations\runner.py                                      1270         "fx_rates":
                                                                                           {"jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"},
D:\winprojects\analyzer\src\migrations\runner.py                                      1275
                                                                                           "effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day",
D:\winprojects\analyzer\src\migrations\runner.py                                      1278             "software_use_st
                                                                                           art_jalali_year", "software_
                                                                                           use_start_jalali_month",
D:\winprojects\analyzer\src\migrations\runner.py                                      1279             "software_use_st
                                                                                           art_jalali_day",
D:\winprojects\analyzer\src\migrations\runner.py                                      1298         ("market_daily",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"), True),
D:\winprojects\analyzer\src\migrations\runner.py                                      1299         ("fx_rates",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"), True),
D:\winprojects\analyzer\src\migrations\runner.py                                      1302         ("canonical_share_ob
                                                                                           servations",
                                                                                           ("effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day"),
                                                                                           False),
D:\winprojects\analyzer\src\migrations\runner.py                                      1303         ("company_software_l
                                                                                           ifecycle", ("software_use_st
                                                                                           art_jalali_year", "software_
                                                                                           use_start_jalali_month", "so
                                                                                           ftware_use_start_jalali_day"
                                                                                           ), False),
D:\winprojects\analyzer\src\migrations\runner.py                                      1322             valid = _sqlite_
                                                                                           jalali_date_valid(f'"{year}"
                                                                                           ', f'"{month}"', f'"{day}"')
D:\winprojects\analyzer\src\migrations\runner.py                                      1334
                                                                                           f"Migration 12 found
                                                                                           invalid or incomplete
                                                                                           Jalali date data in
                                                                                           {table}; "
D:\winprojects\analyzer\src\migrations\runner.py                                      1344                 "Migration
                                                                                           12 found a canonical period
                                                                                           whose Jalali start follows
                                                                                           its end; "
D:\winprojects\analyzer\src\migrations\runner.py                                      1361
                                                                                           ("market_daily", "market",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      1362             ("fx_rates",
                                                                                           "fx", ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      1365             ("canonical_shar
                                                                                           e_observations",
                                                                                           "share_effective",
                                                                                           ("effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      1366             ("company_softwa
                                                                                           re_lifecycle",
                                                                                           "software_use_start", ("soft
                                                                                           ware_use_start_jalali_year",
                                                                                            "software_use_start_jalali_
                                                                                           month", "software_use_start_
                                                                                           jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      1369             valid = _sqlite_
                                                                                           jalali_date_valid(y, m, d)
D:\winprojects\analyzer\src\migrations\runner.py                                      1371             if table in
                                                                                           {"market_daily",
                                                                                           "fx_rates"}:
D:\winprojects\analyzer\src\migrations\runner.py                                      1376                 trigger = f"
                                                                                           trg_{prefix}_jalali_valid_{o
                                                                                           peration.lower()}"
D:\winprojects\analyzer\src\migrations\runner.py                                      1379                     f"WHEN
                                                                                           {trigger_when} BEGIN SELECT
                                                                                           RAISE(ABORT,
                                                                                           'INVALID_JALALI_DATE'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      1386             "BEGIN SELECT
                                                                                           RAISE(ABORT, 'INVALID_JALALI
                                                                                           _PERIOD_ORDER'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      1392             "BEGIN SELECT
                                                                                           RAISE(ABORT, 'INVALID_JALALI
                                                                                           _PERIOD_ORDER'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      1548
                                                                                           "market_daily_corrections",
                                                                                           "application_users",
                                                                                           "application_sessions",
D:\winprojects\analyzer\src\migrations\runner.py                                      1606 def _apply_market_daily_jala
                                                                                           li_components_connection(con
                                                                                           nection: Connection) ->
                                                                                           None:
D:\winprojects\analyzer\src\migrations\runner.py                                      1607     for column_name in
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"):
D:\winprojects\analyzer\src\migrations\runner.py                                      1609             connection,
                                                                                           "market_daily",
                                                                                           column_name, "INTEGER"
D:\winprojects\analyzer\src\migrations\runner.py                                      1613 def _apply_fx_rates_jalali_c
                                                                                           omponents_connection(connect
                                                                                           ion: Connection) -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                      1614     for column_name in
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"):
D:\winprojects\analyzer\src\migrations\runner.py                                      1616             connection,
                                                                                           "fx_rates", column_name,
                                                                                           "INTEGER"
D:\winprojects\analyzer\src\migrations\runner.py                                      1664             "AND
                                                                                           (NEW.effective_jalali_year
                                                                                           > lifecycle.software_use_sta
                                                                                           rt_jalali_year OR "
D:\winprojects\analyzer\src\migrations\runner.py                                      1665
                                                                                           "(NEW.effective_jalali_year
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_year AND "
D:\winprojects\analyzer\src\migrations\runner.py                                      1666
                                                                                           "NEW.effective_jalali_month
                                                                                           > lifecycle.software_use_sta
                                                                                           rt_jalali_month) OR "
D:\winprojects\analyzer\src\migrations\runner.py                                      1667
                                                                                           "(NEW.effective_jalali_year
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_year AND "
D:\winprojects\analyzer\src\migrations\runner.py                                      1668
                                                                                           "NEW.effective_jalali_month
                                                                                           = lifecycle.software_use_sta
                                                                                           rt_jalali_month AND "
D:\winprojects\analyzer\src\migrations\runner.py                                      1669
                                                                                           "NEW.effective_jalali_day
                                                                                           >= lifecycle.software_use_st
                                                                                           art_jalali_day))) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1679             "AND previous.ef
                                                                                           fective_jalali_year =
                                                                                           NEW.effective_jalali_year "
D:\winprojects\analyzer\src\migrations\runner.py                                      1680             "AND previous.ef
                                                                                           fective_jalali_month =
                                                                                           NEW.effective_jalali_month "
D:\winprojects\analyzer\src\migrations\runner.py                                      1681             "AND previous.ef
                                                                                           fective_jalali_day =
                                                                                           NEW.effective_jalali_day)
                                                                                           OR "
D:\winprojects\analyzer\src\migrations\runner.py                                      1868 def _apply_canonical_jalali_
                                                                                           excel_schema_connection(conn
                                                                                           ection: Connection) -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                      1897     """CHANGE-010:
                                                                                           EXCHANGE_CENTER, Jalali
                                                                                           natural keys, and approval
                                                                                           scopes."""
D:\winprojects\analyzer\src\migrations\runner.py                                      1901     required =
                                                                                           {"market_daily",
                                                                                           "fx_rates",
                                                                                           "fx_conversion_rules",
                                                                                           "canonical_approvals",
                                                                                           "canonical_fact_provenance"}
D:\winprojects\analyzer\src\migrations\runner.py                                      1907             "SELECT
                                                                                           COUNT(*) FROM (SELECT
                                                                                           company_id, jalali_year,
                                                                                           jalali_month, jalali_day "
D:\winprojects\analyzer\src\migrations\runner.py                                      1908             "FROM
                                                                                           market_daily WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL "
D:\winprojects\analyzer\src\migrations\runner.py                                      1909             "GROUP BY
                                                                                           company_id, jalali_year,
                                                                                           jalali_month, jalali_day
                                                                                           HAVING COUNT(*) > 1)"
D:\winprojects\analyzer\src\migrations\runner.py                                      1912             "SELECT
                                                                                           COUNT(*) FROM (SELECT
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day, currency_from,
                                                                                           currency_to, rate_type "
D:\winprojects\analyzer\src\migrations\runner.py                                      1913             "FROM fx_rates
                                                                                           WHERE jalali_year IS NOT
                                                                                           NULL AND jalali_month IS
                                                                                           NOT NULL AND jalali_day IS
                                                                                           NOT NULL "
D:\winprojects\analyzer\src\migrations\runner.py                                      1914             "GROUP BY
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day, currency_from,
                                                                                           currency_to, rate_type
                                                                                           HAVING COUNT(*) > 1)"
D:\winprojects\analyzer\src\migrations\runner.py                                      1917             raise
                                                                                           RuntimeError("Cannot
                                                                                           enforce Jalali uniqueness:
                                                                                           duplicate MarketDaily or FX
                                                                                           natural keys exist.")
D:\winprojects\analyzer\src\migrations\runner.py                                      1918         for table_name in
                                                                                           ("market_daily",
                                                                                           "fx_rates"):
D:\winprojects\analyzer\src\migrations\runner.py                                      1921
                                                                                           "(jalali_year IS NOT NULL
                                                                                           OR jalali_month IS NOT NULL
                                                                                           OR jalali_day IS NOT NULL)
                                                                                           AND "
D:\winprojects\analyzer\src\migrations\runner.py                                      1922
                                                                                           "(jalali_year IS NULL OR
                                                                                           jalali_month IS NULL OR
                                                                                           jalali_day IS NULL)"
D:\winprojects\analyzer\src\migrations\runner.py                                      1925                 raise
                                                                                           RuntimeError(f"Cannot
                                                                                           enforce Jalali identity
                                                                                           completeness: partial date
                                                                                           exists in {table_name}.")
D:\winprojects\analyzer\src\migrations\runner.py                                      1927         _sqlite_rebuild_rate
                                                                                           _type_check(connection,
                                                                                           "fx_rates")
D:\winprojects\analyzer\src\migrations\runner.py                                      1937             "CREATE UNIQUE
                                                                                           INDEX IF NOT EXISTS uq_marke
                                                                                           t_daily_jalali_identity "
D:\winprojects\analyzer\src\migrations\runner.py                                      1938             "ON
                                                                                           market_daily(company_id,
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1939             "WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL"
D:\winprojects\analyzer\src\migrations\runner.py                                      1942             "CREATE UNIQUE
                                                                                           INDEX IF NOT EXISTS
                                                                                           uq_fx_jalali_identity "
D:\winprojects\analyzer\src\migrations\runner.py                                      1943             "ON
                                                                                           fx_rates(jalali_year,
                                                                                           jalali_month, jalali_day,
                                                                                           currency_from, currency_to,
                                                                                           rate_type) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1944             "WHERE
                                                                                           jalali_year IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT NULL"
D:\winprojects\analyzer\src\migrations\runner.py                                      1946         for table_name,
                                                                                           prefix in (("market_daily",
                                                                                           "market"), ("fx_rates",
                                                                                           "fx")):
D:\winprojects\analyzer\src\migrations\runner.py                                      1948                 trigger = f"
                                                                                           trg_{prefix}_jalali_identity
                                                                                           _{operation.lower()}_complet
                                                                                           e"
D:\winprojects\analyzer\src\migrations\runner.py                                      1951                     "WHEN
                                                                                           (NEW.jalali_year IS NULL
                                                                                           AND (NEW.jalali_month IS
                                                                                           NOT NULL OR NEW.jalali_day
                                                                                           IS NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1952                     "OR
                                                                                           (NEW.jalali_month IS NULL
                                                                                           AND (NEW.jalali_year IS NOT
                                                                                           NULL OR NEW.jalali_day IS
                                                                                           NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1953                     "OR
                                                                                           (NEW.jalali_day IS NULL AND
                                                                                           (NEW.jalali_year IS NOT
                                                                                           NULL OR NEW.jalali_month IS
                                                                                           NOT NULL)) "
D:\winprojects\analyzer\src\migrations\runner.py                                      1954                     "BEGIN
                                                                                           SELECT RAISE(ABORT, 'JALALI_
                                                                                           IDENTITY_INCOMPLETE'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      1958 def _apply_valid_jalali_and_
                                                                                           derived_input_guards_connect
                                                                                           ion(connection: Connection)
                                                                                           -> None:
D:\winprojects\analyzer\src\migrations\runner.py                                      1959     """CHANGE-012: enforce
                                                                                           source-input uniqueness and
                                                                                           real Jalali dates in
                                                                                           SQLite."""
D:\winprojects\analyzer\src\migrations\runner.py                                      1967         "market_daily":
                                                                                           {"jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"},
D:\winprojects\analyzer\src\migrations\runner.py                                      1968         "fx_rates":
                                                                                           {"jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"},
D:\winprojects\analyzer\src\migrations\runner.py                                      1973
                                                                                           "effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day",
D:\winprojects\analyzer\src\migrations\runner.py                                      1976             "software_use_st
                                                                                           art_jalali_year", "software_
                                                                                           use_start_jalali_month",
D:\winprojects\analyzer\src\migrations\runner.py                                      1977             "software_use_st
                                                                                           art_jalali_day",
D:\winprojects\analyzer\src\migrations\runner.py                                      1996         ("market_daily",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"), True),
D:\winprojects\analyzer\src\migrations\runner.py                                      1997         ("fx_rates",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"), True),
D:\winprojects\analyzer\src\migrations\runner.py                                      2000         ("canonical_share_ob
                                                                                           servations",
                                                                                           ("effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day"),
                                                                                           False),
D:\winprojects\analyzer\src\migrations\runner.py                                      2001         ("company_software_l
                                                                                           ifecycle", ("software_use_st
                                                                                           art_jalali_year", "software_
                                                                                           use_start_jalali_month", "so
                                                                                           ftware_use_start_jalali_day"
                                                                                           ), False),
D:\winprojects\analyzer\src\migrations\runner.py                                      2020             valid = _sqlite_
                                                                                           jalali_date_valid(f'"{year}"
                                                                                           ', f'"{month}"', f'"{day}"')
D:\winprojects\analyzer\src\migrations\runner.py                                      2032
                                                                                           f"Migration 12 found
                                                                                           invalid or incomplete
                                                                                           Jalali date data in
                                                                                           {table}; "
D:\winprojects\analyzer\src\migrations\runner.py                                      2042                 "Migration
                                                                                           12 found a canonical period
                                                                                           whose Jalali start follows
                                                                                           its end; "
D:\winprojects\analyzer\src\migrations\runner.py                                      2059
                                                                                           ("market_daily", "market",
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      2060             ("fx_rates",
                                                                                           "fx", ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      2063             ("canonical_shar
                                                                                           e_observations",
                                                                                           "share_effective",
                                                                                           ("effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      2064             ("company_softwa
                                                                                           re_lifecycle",
                                                                                           "software_use_start", ("soft
                                                                                           ware_use_start_jalali_year",
                                                                                            "software_use_start_jalali_
                                                                                           month", "software_use_start_
                                                                                           jalali_day")),
D:\winprojects\analyzer\src\migrations\runner.py                                      2067             valid = _sqlite_
                                                                                           jalali_date_valid(y, m, d)
D:\winprojects\analyzer\src\migrations\runner.py                                      2069             if table in
                                                                                           {"market_daily",
                                                                                           "fx_rates"}:
D:\winprojects\analyzer\src\migrations\runner.py                                      2074                 trigger = f"
                                                                                           trg_{prefix}_jalali_valid_{o
                                                                                           peration.lower()}"
D:\winprojects\analyzer\src\migrations\runner.py                                      2077                     f"WHEN
                                                                                           {trigger_when} BEGIN SELECT
                                                                                           RAISE(ABORT,
                                                                                           'INVALID_JALALI_DATE'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      2084             "BEGIN SELECT
                                                                                           RAISE(ABORT, 'INVALID_JALALI
                                                                                           _PERIOD_ORDER'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      2090             "BEGIN SELECT
                                                                                           RAISE(ABORT, 'INVALID_JALALI
                                                                                           _PERIOD_ORDER'); END"
D:\winprojects\analyzer\src\migrations\runner.py                                      2770     if "market_daily" not
                                                                                           in set(inspect(connection).g
                                                                                           et_table_names()):
D:\winprojects\analyzer\src\migrations\runner.py                                      2772     columns =
                                                                                           {column["name"] for column
                                                                                           in inspect(connection).get_c
                                                                                           olumns("market_daily")}
D:\winprojects\analyzer\src\migrations\runner.py                                      2773     if "source_jalali_date"
                                                                                           not in columns:
D:\winprojects\analyzer\src\migrations\runner.py                                      2774         connection.exec_driv
                                                                                           er_sql("ALTER TABLE
                                                                                           market_daily ADD COLUMN
                                                                                           source_jalali_date
                                                                                           VARCHAR(20)")
D:\winprojects\analyzer\src\migrations\runner.py                                      2776         connection.exec_driv
                                                                                           er_sql("ALTER TABLE
                                                                                           market_daily ADD COLUMN
                                                                                           source_ticker VARCHAR(100)")
D:\winprojects\analyzer\src\migrations\runner.py                                      2778         connection.exec_driv
                                                                                           er_sql("ALTER TABLE
                                                                                           market_daily ADD COLUMN
                                                                                           source_name VARCHAR(200)")
D:\winprojects\analyzer\src\migrations\runner.py                                      2779     actual =
                                                                                           {column["name"] for column
                                                                                           in inspect(connection).get_c
                                                                                           olumns("market_daily")}
D:\winprojects\analyzer\src\migrations\runner.py                                      2781             "trade_count",
                                                                                           "source_jalali_date",
                                                                                           "source_ticker",
                                                                                           "source_name",
D:\winprojects\analyzer\src\migrations\runner.py                                      2782             "jalali_year",
                                                                                           "jalali_month",
D:\winprojects\analyzer\src\migrations\runner.py                                      2783             "jalali_day"}.is
                                                                                           subset(actual):
D:\winprojects\analyzer\src\migrations\runner.py                                      2792     if not {"market_daily",
                                                                                           "companies"}.issubset(set(in
                                                                                           spect(connection).get_table_
                                                                                           names())):
D:\winprojects\analyzer\src\migrations\runner.py                                      2795         Base.metadata.tables
                                                                                           ["market_daily_corrections"]
                                                                                           ,
D:\winprojects\analyzer\src\migrations\runner.py                                      2799         "volume", "value",
                                                                                           "trade_count",
                                                                                           "source_jalali_date",
                                                                                           "source_ticker",
D:\winprojects\analyzer\src\migrations\runner.py                                      2810         "BEFORE INSERT ON
                                                                                           market_daily_corrections
                                                                                           WHEN "
D:\winprojects\analyzer\src\migrations\runner.py                                      2816         "SELECT 1 FROM
                                                                                           market_daily m WHERE m.marke
                                                                                           t_data_id=NEW.market_data_id
                                                                                            "
D:\winprojects\analyzer\src\migrations\runner.py                                      2821         "CREATE TRIGGER IF
                                                                                           NOT EXISTS trg_market_daily_
                                                                                           identity_immutable "
D:\winprojects\analyzer\src\migrations\runner.py                                      2822         "BEFORE UPDATE ON
                                                                                           market_daily WHEN "
D:\winprojects\analyzer\src\migrations\runner.py                                      2824         "OLD.trade_date IS
                                                                                           NOT NEW.trade_date OR
                                                                                           OLD.jalali_year IS NOT
                                                                                           NEW.jalali_year OR "
D:\winprojects\analyzer\src\migrations\runner.py                                      2825         "OLD.jalali_month
                                                                                           IS NOT NEW.jalali_month OR
                                                                                           OLD.jalali_day IS NOT
                                                                                           NEW.jalali_day "
D:\winprojects\analyzer\src\migrations\runner.py                                      2829         "CREATE TRIGGER IF
                                                                                           NOT EXISTS trg_market_daily_
                                                                                           correction_required "
D:\winprojects\analyzer\src\migrations\runner.py                                      2830         "BEFORE UPDATE ON
                                                                                           market_daily WHEN "
D:\winprojects\analyzer\src\migrations\runner.py                                      2832         "SELECT 1 FROM
                                                                                           market_daily_corrections c
                                                                                           WHERE c.market_data_id=OLD.m
                                                                                           arket_data_id "
D:\winprojects\analyzer\src\migrations\runner.py                                      2839             f"CREATE
                                                                                           TRIGGER IF NOT EXISTS trg_ma
                                                                                           rket_daily_corrections_no_{o
                                                                                           peration.lower()} "
D:\winprojects\analyzer\src\migrations\runner.py                                      2840             f"BEFORE
                                                                                           {operation} ON
                                                                                           market_daily_corrections "
D:\winprojects\analyzer\src\migrations\runner.py                                      2846
                                                                                           "market_daily_corrections"
D:\winprojects\analyzer\src\migrations\runner.py                                      3085             or
                                                                                           "EFFECTIVE_JALALI_YEAR" in
                                                                                           normalized):
D:\winprojects\analyzer\src\migrations\runner.py                                      3224         Migration(5, "market
                                                                                           _daily_jalali_components", a
                                                                                           pply_connection=_apply_marke
                                                                                           t_daily_jalali_components_co
                                                                                           nnection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3225         Migration(6, "fx_rat
                                                                                           es_jalali_components", apply
                                                                                           _connection=_apply_fx_rates_
                                                                                           jalali_components_connection
                                                                                           ),
D:\winprojects\analyzer\src\migrations\runner.py                                      3228         Migration(9, "canoni
                                                                                           cal_jalali_excel_writer", ap
                                                                                           ply_connection=_apply_canoni
                                                                                           cal_jalali_excel_schema_conn
                                                                                           ection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3231         Migration(12, "valid
                                                                                           _jalali_and_derived_input_gu
                                                                                           ards", apply_connection=_app
                                                                                           ly_valid_jalali_and_derived_
                                                                                           input_guards_connection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3244         Migration(25, "marke
                                                                                           t_daily_correction_workflow"
                                                                                           , apply_connection=_apply_ma
                                                                                           rket_correction_workflow_con
                                                                                           nection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3253         Migration(10, "canon
                                                                                           ical_jalali_excel_writer_aft
                                                                                           er_legacy_v9", apply_connect
                                                                                           ion=_apply_canonical_jalali_
                                                                                           excel_schema_connection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3256         Migration(13, "valid
                                                                                           _jalali_and_derived_input_gu
                                                                                           ards_after_legacy_v9", apply
                                                                                           _connection=_apply_valid_jal
                                                                                           ali_and_derived_input_guards
                                                                                           _connection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3269         Migration(26, "marke
                                                                                           t_daily_correction_workflow_
                                                                                           after_legacy_v9", apply_conn
                                                                                           ection=_apply_market_correct
                                                                                           ion_workflow_connection),
D:\winprojects\analyzer\src\migrations\runner.py                                      3340             "canonical_jalal
                                                                                           i_excel_writer",
D:\winprojects\analyzer\src\models\canonical.py                                          4 tables are the
                                                                                           Jalali-native write/read
                                                                                           boundary for newly admitted
                                                                                           facts.
D:\winprojects\analyzer\src\models\canonical_share.py                                   16     effective_jalali_year =
                                                                                           Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   17     effective_jalali_month
                                                                                           = Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   18     effective_jalali_day =
                                                                                           Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   33         CheckConstraint("eff
                                                                                           ective_jalali_year > 0", nam
                                                                                           e="chk_share_observation_yea
                                                                                           r"),
D:\winprojects\analyzer\src\models\canonical_share.py                                   34         CheckConstraint("eff
                                                                                           ective_jalali_month BETWEEN
                                                                                           1 AND 12", name="chk_share_o
                                                                                           bservation_month"),
D:\winprojects\analyzer\src\models\canonical_share.py                                   35         CheckConstraint("eff
                                                                                           ective_jalali_day BETWEEN 1
                                                                                           AND 31", name="chk_share_obs
                                                                                           ervation_day"),
D:\winprojects\analyzer\src\models\canonical_share.py                                   39             "company_id",
                                                                                           "effective_jalali_year",
                                                                                           "effective_jalali_month",
                                                                                           "effective_jalali_day",
D:\winprojects\analyzer\src\models\canonical_share.py                                   51     software_use_start_jalal
                                                                                           i_year = Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   52     software_use_start_jalal
                                                                                           i_month = Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   53     software_use_start_jalal
                                                                                           i_day = Column(Integer,
                                                                                           nullable=False)
D:\winprojects\analyzer\src\models\canonical_share.py                                   56         CheckConstraint("sof
                                                                                           tware_use_start_jalali_year
                                                                                           > 0", name="chk_software_sta
                                                                                           rt_year"),
D:\winprojects\analyzer\src\models\canonical_share.py                                   57         CheckConstraint("sof
                                                                                           tware_use_start_jalali_month
                                                                                            BETWEEN 1 AND 12", name="ch
                                                                                           k_software_start_month"),
D:\winprojects\analyzer\src\models\canonical_share.py                                   58         CheckConstraint("sof
                                                                                           tware_use_start_jalali_day
                                                                                           BETWEEN 1 AND 31", name="chk
                                                                                           _software_start_day"),
D:\winprojects\analyzer\src\models\feed_profile.py                                      91     calendar =
                                                                                           Column(String(12),
                                                                                           nullable=False,
                                                                                           default="JALALI", server_def
                                                                                           ault=text("'JALALI'"))
D:\winprojects\analyzer\src\models\feed_profile.py                                      97
                                                                                           CheckConstraint("calendar =
                                                                                           'JALALI'", name="chk_feed_ma
                                                                                           rket_calendar"),
D:\winprojects\analyzer\src\models\feed_profile.py                                     116     calendar =
                                                                                           Column(String(12),
                                                                                           nullable=False,
                                                                                           default="JALALI", server_def
                                                                                           ault=text("'JALALI'"))
D:\winprojects\analyzer\src\models\feed_profile.py                                     128         CheckConstraint("cal
                                                                                           endar='JALALI'", name="chk_f
                                                                                           eed_fx_calendar"),
D:\winprojects\analyzer\src\models\fx.py                                                 6     __tablename__ =
                                                                                           "fx_rates"
D:\winprojects\analyzer\src\models\fx.py                                                 9     # Gregorian Date
                                                                                           retained for backward
                                                                                           compatibility; NULL for
                                                                                           Jalali-sourced rows (same
                                                                                           policy as
                                                                                           market_daily.trade_date).
D:\winprojects\analyzer\src\models\fx.py                                                11     # Jalali components
                                                                                           from source string only —
                                                                                           no Jalali→Gregorian
                                                                                           conversion (same as
                                                                                           CHANGE-005 / market_daily).
D:\winprojects\analyzer\src\models\fx.py                                                12     jalali_year =
                                                                                           Column(Integer,
                                                                                           nullable=True)
D:\winprojects\analyzer\src\models\fx.py                                                13     jalali_month =
                                                                                           Column(Integer,
                                                                                           nullable=True)  # 1..12
D:\winprojects\analyzer\src\models\fx.py                                                14     jalali_day =
                                                                                           Column(Integer,
                                                                                           nullable=True)
D:\winprojects\analyzer\src\models\fx.py                                                28             "jalali_month
                                                                                           IS NULL OR (jalali_month >=
                                                                                           1 AND jalali_month <= 12)",
D:\winprojects\analyzer\src\models\fx.py                                                29
                                                                                           name="chk_fx_jalali_month",
D:\winprojects\analyzer\src\models\fx.py                                                32             "jalali_day IS
                                                                                           NULL OR (jalali_day >= 1
                                                                                           AND jalali_day <= 31)",
D:\winprojects\analyzer\src\models\fx.py                                                33
                                                                                           name="chk_fx_jalali_day",
D:\winprojects\analyzer\src\models\fx.py                                                36             "(jalali_year
                                                                                           IS NULL AND jalali_month IS
                                                                                           NULL AND jalali_day IS
                                                                                           NULL) OR "
D:\winprojects\analyzer\src\models\fx.py                                                37             "(jalali_year
                                                                                           IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT
                                                                                           NULL)",
D:\winprojects\analyzer\src\models\fx.py                                                38             name="chk_fx_jal
                                                                                           ali_identity_complete",
D:\winprojects\analyzer\src\models\fx.py                                                40         Index("uq_fx_jalali_
                                                                                           identity", "jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day",
D:\winprojects\analyzer\src\models\fx.py                                                42               sqlite_where=t
                                                                                           ext("jalali_year IS NOT
                                                                                           NULL AND jalali_month IS
                                                                                           NOT NULL AND jalali_day IS
                                                                                           NOT NULL")),
D:\winprojects\analyzer\src\models\market.py                                             6     __tablename__ =
                                                                                           "market_daily"
D:\winprojects\analyzer\src\models\market.py                                            10     trade_date =
                                                                                           Column(Date, nullable=True)
                                                                                            # retained for backward
                                                                                           compatibility; may be null
                                                                                           for Jalali-sourced rows
D:\winprojects\analyzer\src\models\market.py                                            11     # Jalali components
                                                                                           (source calendar). Month is
                                                                                           independent of year for
                                                                                           cross-year same-month
                                                                                           analysis.
D:\winprojects\analyzer\src\models\market.py                                            12     jalali_year =
                                                                                           Column(Integer,
                                                                                           nullable=True)
D:\winprojects\analyzer\src\models\market.py                                            13     jalali_month =
                                                                                           Column(Integer,
                                                                                           nullable=True)  # 1..12
D:\winprojects\analyzer\src\models\market.py                                            14     jalali_day =
                                                                                           Column(Integer,
                                                                                           nullable=True)
D:\winprojects\analyzer\src\models\market.py                                            23     source_jalali_date =
                                                                                           Column(String(20),
                                                                                           nullable=True)
D:\winprojects\analyzer\src\models\market.py                                            31             "jalali_month
                                                                                           IS NULL OR (jalali_month >=
                                                                                           1 AND jalali_month <= 12)",
D:\winprojects\analyzer\src\models\market.py                                            32
                                                                                           name="chk_jalali_month",
D:\winprojects\analyzer\src\models\market.py                                            35             "jalali_day IS
                                                                                           NULL OR (jalali_day >= 1
                                                                                           AND jalali_day <= 31)",
D:\winprojects\analyzer\src\models\market.py                                            36
                                                                                           name="chk_jalali_day",
D:\winprojects\analyzer\src\models\market.py                                            39             "(jalali_year
                                                                                           IS NULL AND jalali_month IS
                                                                                           NULL AND jalali_day IS
                                                                                           NULL) OR "
D:\winprojects\analyzer\src\models\market.py                                            40             "(jalali_year
                                                                                           IS NOT NULL AND
                                                                                           jalali_month IS NOT NULL
                                                                                           AND jalali_day IS NOT
                                                                                           NULL)",
D:\winprojects\analyzer\src\models\market.py                                            41             name="chk_market
                                                                                           _jalali_identity_complete",
D:\winprojects\analyzer\src\models\market.py                                            43         Index("uq_market_dai
                                                                                           ly_jalali_identity",
                                                                                           "company_id",
                                                                                           "jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day",
D:\winprojects\analyzer\src\models\market.py                                            45               sqlite_where=t
                                                                                           ext("jalali_year IS NOT
                                                                                           NULL AND jalali_month IS
                                                                                           NOT NULL AND jalali_day IS
                                                                                           NOT NULL")),
D:\winprojects\analyzer\src\models\market.py                                            52     __tablename__ =
                                                                                           "market_daily_corrections"
D:\winprojects\analyzer\src\models\market.py                                            56         Integer, ForeignKey(
                                                                                           "market_daily.market_data_id
                                                                                           ", ondelete="RESTRICT"),
D:\winprojects\analyzer\src\preflight\market_fx.py                                      36 def _jalali(value: Any) ->
                                                                                           bool:
D:\winprojects\analyzer\src\preflight\market_fx.py                                      42     limit = 31 if m <= 6
                                                                                           else 30 if m <= 11 else (30
                                                                                           if _jalali_leap(y) else 29)
D:\winprojects\analyzer\src\preflight\market_fx.py                                      46 def _jalali_leap(year: int)
                                                                                           -> bool:
D:\winprojects\analyzer\src\preflight\market_fx.py                                     142         date_valid =
                                                                                           bool(date and _jalali(date))
D:\winprojects\analyzer\src\preflight\market_fx.py                                     144             _issue(issues,
                                                                                           "FAIL",
                                                                                           "INVALID_JALALI_DATE",
                                                                                           f"CSV line {line}: J-Date
                                                                                           is missing or invalid
                                                                                           (source={date!r}).")
D:\winprojects\analyzer\src\preflight\market_fx.py                                     193         elif "invalid
                                                                                           Jalali date" in message:
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                          1 """Synthetic-only Market/FX
                                                                                           Jalali tuple query.
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         14 from src.core.jalali import
                                                                                           is_valid_jalali_components
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         17 QUERY_ID = "G2.MARKET_FX.JAL
                                                                                           ALI_TUPLE_CURRENT_STATE"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         21 SELECTION_SCOPE =
                                                                                           "NON_NULL_JALALI_TUPLE_ONLY"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         23 STATEMENT_ID = "stmt.market_
                                                                                           fx_jalali_current_state.v1"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         26     ("market_daily",
                                                                                           "market_data_id"),
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         27     ("fx_rates",
                                                                                           "fx_rate_id"),
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         29 _COMPONENTS =
                                                                                           ("jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day")
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         34     "market_daily": (
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         35         "SELECT
                                                                                           market_data_id,
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         36         "FROM market_daily "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         37         "WHERE jalali_year
                                                                                           IS NOT NULL OR jalali_month
                                                                                           IS NOT NULL "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         38         "OR jalali_day IS
                                                                                           NOT NULL ORDER BY
                                                                                           market_data_id ASC"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         40     "fx_rates": (
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         41         "SELECT fx_rate_id,
                                                                                           jalali_year, jalali_month,
                                                                                           jalali_day "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         42         "FROM fx_rates "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         43         "WHERE jalali_year
                                                                                           IS NOT NULL OR jalali_month
                                                                                           IS NOT NULL "
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         44         "OR jalali_day IS
                                                                                           NOT NULL ORDER BY
                                                                                           fx_rate_id ASC"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         91         CREATE TABLE
                                                                                           market_daily (
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         93             jalali_year
                                                                                           INTEGER,
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         94             jalali_month
                                                                                           INTEGER,
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         95             jalali_day
                                                                                           INTEGER
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         97         CREATE TABLE
                                                                                           fx_rates (
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                         99             jalali_year
                                                                                           INTEGER,
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        100             jalali_month
                                                                                           INTEGER,
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        101             jalali_day
                                                                                           INTEGER,
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        134             "market_daily",
                                                                                           "fx_rates"
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        242             "reason_code": "
                                                                                           JALALI_COMPONENT_TYPE_INVALI
                                                                                           D",
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        251             "reason_code":
                                                                                           "JALALI_TUPLE_INCOMPLETE",
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        257     if not is_valid_jalali_c
                                                                                           omponents(year, month, day):
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        260             "reason_code":
                                                                                           "JALALI_DATE_INVALID",
D:\winprojects\analyzer\src\preflight\market_fx_jalali_query.py                        360 def run_synthetic_market_fx_
                                                                                           jalali_query(
D:\winprojects\analyzer\src\scripts\audit_codal_fiscal_year_metadata.py                 69     """Fetch main-issuer
                                                                                           financial-statement filings
                                                                                           for one exact Jalali
                                                                                           year-end."""
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           20     (5, "market_daily_jalali
                                                                                           _components"),
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           21     (6, "fx_rates_jalali_com
                                                                                           ponents"),
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           25     (10, "canonical_jalali_e
                                                                                           xcel_writer_after_legacy_v9"
                                                                                           ),
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           28     (13, "valid_jalali_and_d
                                                                                           erived_input_guards_after_le
                                                                                           gacy_v9"),
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           40     "uq_market_daily_jalali_
                                                                                           identity",
                                                                                           "uq_fx_jalali_identity",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           49     "trg_market_jalali_valid
                                                                                           _insert", "trg_market_jalali
                                                                                           _valid_update",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           50     "trg_fx_jalali_valid_ins
                                                                                           ert", "trg_fx_jalali_valid_u
                                                                                           pdate",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           51     "trg_canonical_period_st
                                                                                           art_jalali_valid_insert",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           52     "trg_canonical_period_st
                                                                                           art_jalali_valid_update",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           53     "trg_canonical_period_en
                                                                                           d_jalali_valid_insert",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           54     "trg_canonical_period_en
                                                                                           d_jalali_valid_update",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           55     "trg_share_effective_jal
                                                                                           ali_valid_insert",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           56     "trg_share_effective_jal
                                                                                           ali_valid_update",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           57     "trg_software_use_start_
                                                                                           jalali_valid_insert",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           58     "trg_software_use_start_
                                                                                           jalali_valid_update",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           61     "trg_market_jalali_ident
                                                                                           ity_insert_complete",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           62     "trg_market_jalali_ident
                                                                                           ity_update_complete",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           63     "trg_fx_jalali_identity_
                                                                                           insert_complete",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py           64     "trg_fx_jalali_identity_
                                                                                           update_complete",
D:\winprojects\analyzer\src\scripts\audit_historical_v9_recovery_candidate.py          201         for table in
                                                                                           ("fx_rates",
                                                                                           "fx_conversion_rules"):
D:\winprojects\analyzer\src\scripts\init_db.py                                          32         if table.name not
                                                                                           in {"industry_catalog_seed_h
                                                                                           istory",
                                                                                           "application_users",
                                                                                           "application_sessions",
                                                                                           "market_daily_corrections"}
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                 26     9: "canonical_jalali_exc
                                                                                           el_writer",
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                 29     12: "valid_jalali_and_de
                                                                                           rived_input_guards",
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                 40     10: "canonical_jalali_ex
                                                                                           cel_writer_after_legacy_v9",
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                 43     13: "valid_jalali_and_de
                                                                                           rived_input_guards_after_leg
                                                                                           acy_v9",
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                 59     if v9_names == ["canonic
                                                                                           al_jalali_excel_writer"]:
D:\winprojects\analyzer\src\scripts\inspect_database_migration_state.py                284     tokens =
                                                                                           ("market_daily_jalali",
                                                                                           "market_jalali",
                                                                                           "fx_jalali",
D:\winprojects\analyzer\src\scripts\recover_historical_v9_database.py                   25     (5, "market_daily_jalali
                                                                                           _components"),
D:\winprojects\analyzer\src\scripts\recover_historical_v9_database.py                   26     (6, "fx_rates_jalali_com
                                                                                           ponents"),
D:\winprojects\analyzer\src\scripts\recover_historical_v9_database.py                   32     (10, "canonical_jalali_e
                                                                                           xcel_writer_after_legacy_v9"
                                                                                           ),
D:\winprojects\analyzer\src\scripts\recover_historical_v9_database.py                   35     (13, "valid_jalali_and_d
                                                                                           erived_input_guards_after_le
                                                                                           gacy_v9"),
D:\winprojects\analyzer\src\scripts\restore_audited_recovery_candidate.py               39     (5, "market_daily_jalali
                                                                                           _components"),
D:\winprojects\analyzer\src\scripts\restore_audited_recovery_candidate.py               40     (6, "fx_rates_jalali_com
                                                                                           ponents"),
D:\winprojects\analyzer\src\scripts\restore_audited_recovery_candidate.py               44     (10, "canonical_jalali_e
                                                                                           xcel_writer_after_legacy_v9"
                                                                                           ),
D:\winprojects\analyzer\src\scripts\restore_audited_recovery_candidate.py               47     (13, "valid_jalali_and_d
                                                                                           erived_input_guards_after_le
                                                                                           gacy_v9"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      36     (5, "market_daily_jalali
                                                                                           _components"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      37     (6, "fx_rates_jalali_com
                                                                                           ponents"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      42     9: "canonical_jalali_exc
                                                                                           el_writer",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      59     10: {"uq_market_daily_ja
                                                                                           lali_identity",
                                                                                           "uq_fx_jalali_identity"},
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      63     "trg_market_jalali_ident
                                                                                           ity_insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      64     "trg_market_jalali_ident
                                                                                           ity_update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      65     "trg_fx_jalali_identity_
                                                                                           insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                      66     "trg_fx_jalali_identity_
                                                                                           update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     253         ("table",
                                                                                           "fx_rates"), ("table",
                                                                                           "fx_conversion_rules"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     270             "trg_market_jala
                                                                                           li_identity_insert_complete"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     271             "trg_market_jala
                                                                                           li_identity_update_complete"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     272             "trg_fx_jalali_i
                                                                                           dentity_insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     273             "trg_fx_jalali_i
                                                                                           dentity_update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     389
                                                                                           required_indexes = {"uq_mark
                                                                                           et_daily_jalali_identity",
                                                                                           "uq_fx_jalali_identity"}
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     391
                                                                                           raise
                                                                                           StopRehearsal("Migration 10
                                                                                           Jalali unique indexes are
                                                                                           incomplete")
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     394                         "trg
                                                                                           _market_jalali_identity_inse
                                                                                           rt_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     395                         "trg
                                                                                           _market_jalali_identity_upda
                                                                                           te_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     396                         "trg
                                                                                           _fx_jalali_identity_insert_c
                                                                                           omplete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     397                         "trg
                                                                                           _fx_jalali_identity_update_c
                                                                                           omplete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_11.py                     400
                                                                                           raise
                                                                                           StopRehearsal("Migration 10
                                                                                           Jalali completeness trigger
                                                                                           set is incomplete")
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      36     (5, "market_daily_jalali
                                                                                           _components"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      37     (6, "fx_rates_jalali_com
                                                                                           ponents"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      42     9: "canonical_jalali_exc
                                                                                           el_writer",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      45     12: "valid_jalali_and_de
                                                                                           rived_input_guards",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      61     10: {"uq_market_daily_ja
                                                                                           lali_identity",
                                                                                           "uq_fx_jalali_identity"},
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      66     "trg_market_jalali_ident
                                                                                           ity_insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      67     "trg_market_jalali_ident
                                                                                           ity_update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      68     "trg_fx_jalali_identity_
                                                                                           insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                      69     "trg_fx_jalali_identity_
                                                                                           update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     256         ("table",
                                                                                           "fx_rates"), ("table",
                                                                                           "fx_conversion_rules"),
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     273             "trg_market_jala
                                                                                           li_identity_insert_complete"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     274             "trg_market_jala
                                                                                           li_identity_update_complete"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     275             "trg_fx_jalali_i
                                                                                           dentity_insert_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     276             "trg_fx_jalali_i
                                                                                           dentity_update_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     284             "trg_market_jala
                                                                                           li_valid_insert", "trg_marke
                                                                                           t_jalali_valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     285             "trg_fx_jalali_v
                                                                                           alid_insert", "trg_fx_jalali
                                                                                           _valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     286             "trg_canonical_p
                                                                                           eriod_start_jalali_valid_ins
                                                                                           ert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     287             "trg_canonical_p
                                                                                           eriod_start_jalali_valid_upd
                                                                                           ate",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     288             "trg_canonical_p
                                                                                           eriod_end_jalali_valid_inser
                                                                                           t",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     289             "trg_canonical_p
                                                                                           eriod_end_jalali_valid_updat
                                                                                           e",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     290             "trg_share_effec
                                                                                           tive_jalali_valid_insert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     291             "trg_share_effec
                                                                                           tive_jalali_valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     292             "trg_software_us
                                                                                           e_start_jalali_valid_insert"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     293             "trg_software_us
                                                                                           e_start_jalali_valid_update"
                                                                                           ,
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     406
                                                                                           required_indexes = {"uq_mark
                                                                                           et_daily_jalali_identity",
                                                                                           "uq_fx_jalali_identity"}
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     408
                                                                                           raise
                                                                                           StopRehearsal("Migration 10
                                                                                           Jalali unique indexes are
                                                                                           incomplete")
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     411                         "trg
                                                                                           _market_jalali_identity_inse
                                                                                           rt_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     412                         "trg
                                                                                           _market_jalali_identity_upda
                                                                                           te_complete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     413                         "trg
                                                                                           _fx_jalali_identity_insert_c
                                                                                           omplete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     414                         "trg
                                                                                           _fx_jalali_identity_update_c
                                                                                           omplete",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     417
                                                                                           raise
                                                                                           StopRehearsal("Migration 10
                                                                                           Jalali completeness trigger
                                                                                           set is incomplete")
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     446                         "trg
                                                                                           _market_jalali_valid_insert"
                                                                                           , "trg_market_jalali_valid_u
                                                                                           pdate",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     447                         "trg
                                                                                           _fx_jalali_valid_insert", "t
                                                                                           rg_fx_jalali_valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     448                         "trg
                                                                                           _canonical_period_start_jala
                                                                                           li_valid_insert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     449                         "trg
                                                                                           _canonical_period_start_jala
                                                                                           li_valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     450                         "trg
                                                                                           _canonical_period_end_jalali
                                                                                           _valid_insert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     451                         "trg
                                                                                           _canonical_period_end_jalali
                                                                                           _valid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     452                         "trg
                                                                                           _share_effective_jalali_vali
                                                                                           d_insert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     453                         "trg
                                                                                           _share_effective_jalali_vali
                                                                                           d_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     454                         "trg
                                                                                           _software_use_start_jalali_v
                                                                                           alid_insert",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     455                         "trg
                                                                                           _software_use_start_jalali_v
                                                                                           alid_update",
D:\winprojects\analyzer\src\scripts\run_staging_migrations_9_12.py                     460
                                                                                           raise
                                                                                           StopRehearsal("Migration 12
                                                                                           Jalali
                                                                                           validation/period-order
                                                                                           trigger set is incomplete")
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                 30     JalaliPeriod,
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                 68
                                                                                           period_start_jalali=(1404,
                                                                                           1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                 69
                                                                                           period_end_jalali=(1404,
                                                                                           12, 29),
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                138         period=JalaliPeriod(
                                                                                           TemporalType.DURATION,
                                                                                           (1404, 1, 1), (1404, 12,
                                                                                           29), DurationBasis.YTD),
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                164
                                                                                           period_start_jalali=(1404,
                                                                                           4, 1),
D:\winprojects\analyzer\src\tests\test_canonical_ingestion_admission.py                165
                                                                                           period_end_jalali=(1404, 6,
                                                                                           31),
D:\winprojects\analyzer\src\tests\test_canonical_queries.py                             13         start_jalali=(1404,
                                                                                           1, 1), end_jalali=(1404,
                                                                                           month, end_day),
D:\winprojects\analyzer\src\tests\test_canonical_queries.py                             32     assert quarters[2].perio
                                                                                           d_start_jalali == (1404, 7,
                                                                                           1)
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                       34             software_use_sta
                                                                                           rt_jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                       35             software_use_sta
                                                                                           rt_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                       36             software_use_sta
                                                                                           rt_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                       58         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                       90         effective_jalali_dat
                                                                                           e=(1404, 2, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      109         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      134         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      138     assert receipt.effective
                                                                                           _jalali_date == (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      160         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      165         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      193         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      198         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      209             effective_jalali
                                                                                           _date=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      221             effective_jalali
                                                                                           _date=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      226 def test_manual_share_date_m
                                                                                           ust_be_valid_jalali_and_comp
                                                                                           any_must_exist(share_session
                                                                                           ):
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      231             effective_jalali
                                                                                           _date=(1404, 12, 30),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      237             effective_jalali
                                                                                           _date=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      246         effective_jalali_dat
                                                                                           e=(1403, 12, 29),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      249     assert receipt.effective
                                                                                           _jalali_date == (1403, 12,
                                                                                           29)
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      282         effective_jalali_dat
                                                                                           e=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      296         effective_jalali_yea
                                                                                           r=effective[0],
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      297         effective_jalali_mon
                                                                                           th=effective[1],
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      298         effective_jalali_day
                                                                                           =effective[2],
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      344     assert
                                                                                           [row.effective_jalali for
                                                                                           row in result.observations]
                                                                                           == [(1404, 1, 1)]
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      347 def test_canonical_weighted_
                                                                                           average_uses_half_open_jalal
                                                                                           i_day_weights_and_provenance
                                                                                           (share_session):
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      358         target_period_start_
                                                                                           jalali=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      359         target_period_end_ja
                                                                                           lali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      381         target_period_start_
                                                                                           jalali=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      382         target_period_end_ja
                                                                                           lali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      398         target_period_start_
                                                                                           jalali=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      399         target_period_end_ja
                                                                                           lali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      416             company_id=compa
                                                                                           ny.company_id, software_use_
                                                                                           start_jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      417             software_use_sta
                                                                                           rt_jalali_month=1, software_
                                                                                           use_start_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      422             target_period_st
                                                                                           art_jalali=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      423             target_period_en
                                                                                           d_jalali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      450             target_period_st
                                                                                           art_jalali=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      451             target_period_en
                                                                                           d_jalali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      458     assert
                                                                                           result.window_start_jalali
                                                                                           == (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      459     assert
                                                                                           result.window_end_jalali ==
                                                                                           (1404, 1, 31)
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      468             target_period_st
                                                                                           art_jalali=start,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      469             target_period_en
                                                                                           d_jalali=end,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      476 def test_canonical_weighted_
                                                                                           shares_fail_closed_for_inval
                                                                                           id_jalali_dates(share_sessio
                                                                                           n):
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      484             target_period_st
                                                                                           art_jalali=start,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      485             target_period_en
                                                                                           d_jalali=end,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      496         target_period_start_
                                                                                           jalali=(1404, 2, 1),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      497         target_period_end_ja
                                                                                           lali=(1404, 1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      510
                                                                                           effective_jalali_year=1404,
                                                                                           effective_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      511
                                                                                           effective_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      524             effective_jalali
                                                                                           _date=(1404, 1, 1),
                                                                                           recorded_by=" ",
D:\winprojects\analyzer\src\tests\test_canonical_share_history.py                      530             effective_jalali
                                                                                           _date=(1404, 1, 1),
                                                                                           recorded_by="operator",
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                      35         start_jalali=(1404,
                                                                                           end_month, month_end) if
                                                                                           temporal == "INSTANT" else
                                                                                           (1404, start_month, 1),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                      36         end_jalali=(1404,
                                                                                           end_month, month_end),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     200     # Both spans have a
                                                                                           valid Jalali start,
                                                                                           month-end, and supported
                                                                                           3/6-month
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     246
                                                                                           window_start_jalali=(1404,
                                                                                           1, 1),
                                                                                           window_end_jalali=(1404, 1,
                                                                                           31),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     286         canonical_target_per
                                                                                           iod_start_jalali=(1404, 1,
                                                                                           1),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     287         canonical_target_per
                                                                                           iod_end_jalali=(1404, 1,
                                                                                           31),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     290     assert captured_share_kw
                                                                                           args["target_period_start_ja
                                                                                           lali"] == (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     291     assert captured_share_kw
                                                                                           args["target_period_end_jala
                                                                                           li"] == (1404, 1, 31)
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     322             canonical_target
                                                                                           _period_start_jalali=(1404,
                                                                                           1, 1),
D:\winprojects\analyzer\src\tests\test_canonical_stage5_adapter.py                     323             canonical_target
                                                                                           _period_end_jalali=(1404,
                                                                                           1, 31),
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      22
                                                                                           source_scale="scale-unit",
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      30     end = end or
                                                                                           binding.period_end_jalali
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      34         start_jalali=(1404,
                                                                                           start_month, 1),
                                                                                           end_jalali=end,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      52         facts, bindings,
                                                                                           company_id=7, period_id=22,
                                                                                           period_end_jalali=period_end
                                                                                           ,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      81
                                                                                           duration_basis="YTD",
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                      91
                                                                                           duration_basis="YTD",
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                     107
                                                                                           duration_basis="YTD",
                                                                                           period_end_jalali=(1404, 3,
                                                                                           31),
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                     116
                                                                                           duration_basis="YTD",
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                     127
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                     166         object(), 7,
                                                                                           period_id=22,
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_stage6_adapter.py                     183             object(), 7,
                                                                                           period_id=22,
                                                                                           period_end_jalali=_PERIOD,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                              35     ApprovedSelection,
                                                                                           CanonicalInputSpec,
                                                                                           DurationBasis,
                                                                                           JalaliPeriod, TemporalType,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                              75             company_id=compa
                                                                                           ny.company_id, software_use_
                                                                                           start_jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                              76             software_use_sta
                                                                                           rt_jalali_month=1, software_
                                                                                           use_start_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                              83
                                                                                           effective_jalali_year=1404,
                                                                                           effective_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                              84
                                                                                           effective_jalali_day=1,
                                                                                           recorded_at=datetime(2025,
                                                                                           3, 22),
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             264                 company_id=i
                                                                                           ncomplete.company_id, softwa
                                                                                           re_use_start_jalali_year=140
                                                                                           4,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             265                 software_use
                                                                                           _start_jalali_month=1, softw
                                                                                           are_use_start_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             340         period=JalaliPeriod(
                                                                                           TemporalType.DURATION,
                                                                                           (1404, 1, 1), (1404, 3,
                                                                                           31), DurationBasis.YTD),
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             367         assert
                                                                                           facts[0].start_jalali ==
                                                                                           (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             368         assert
                                                                                           facts[0].end_jalali ==
                                                                                           (1404, 3, 31)
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             456         assert ledger[9][1]
                                                                                           == "canonical_jalali_excel_w
                                                                                           riter_after_legacy_v9"
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             458         assert
                                                                                           {"canonical_approvals", "can
                                                                                           onical_fact_provenance",
                                                                                           "market_daily",
                                                                                           "fx_rates"}.issubset(
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             464 def test_migration_ten_adds_
                                                                                           jalali_keys_scope_and_source
                                                                                           _token_and_is_idempotent(db)
                                                                                           :
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             467         indexes =
                                                                                           {item["name"] for item in in
                                                                                           spect(engine).get_indexes("m
                                                                                           arket_daily")}
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             468         fx_indexes =
                                                                                           {item["name"] for item in in
                                                                                           spect(engine).get_indexes("f
                                                                                           x_rates")}
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             472     assert "uq_market_daily_
                                                                                           jalali_identity" in indexes
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             473     assert
                                                                                           "uq_fx_jalali_identity" in
                                                                                           fx_indexes
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             480     ("market_daily", "uq_mar
                                                                                           ket_daily_jalali_identity",
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             481      "INSERT INTO
                                                                                           market_daily (company_id,jal
                                                                                           ali_year,jalali_month,jalali
                                                                                           _day) VALUES
                                                                                           (1,1404,1,1),(1,1404,1,1)"),
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             482     ("fx_rates",
                                                                                           "uq_fx_jalali_identity",
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             483      "INSERT INTO fx_rates (
                                                                                           jalali_year,jalali_month,jal
                                                                                           ali_day,currency_from,curren
                                                                                           cy_to,rate,rate_type) "
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             493     if table_name ==
                                                                                           "market_daily":
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             514             "CREATE TABLE
                                                                                           fx_rates (fx_rate_id
                                                                                           INTEGER PRIMARY KEY,
                                                                                           rate_type TEXT NOT NULL, "
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             517         connection.execute(t
                                                                                           ext("INSERT INTO fx_rates
                                                                                           VALUES (1,'FREE_MARKET')"))
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             518         connection.execute(t
                                                                                           ext("CREATE TABLE
                                                                                           fx_rates__migration10
                                                                                           (payload TEXT NOT NULL)"))
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             519         connection.execute(t
                                                                                           ext("INSERT INTO
                                                                                           fx_rates__migration10
                                                                                           VALUES ('preserve')"))
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             522             migration_runner
                                                                                           ._sqlite_rebuild_rate_type_c
                                                                                           heck(connection, "fx_rates")
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             524         assert connection.ex
                                                                                           ecute(text("SELECT payload
                                                                                           FROM fx_rates__migration10")
                                                                                           ).scalar_one() == "preserve"
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             640             company_id=secon
                                                                                           d.company_id, software_use_s
                                                                                           tart_jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             641             software_use_sta
                                                                                           rt_jalali_month=1, software_
                                                                                           use_start_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             646
                                                                                           effective_jalali_year=1404,
                                                                                           effective_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             647
                                                                                           effective_jalali_day=1,
                                                                                           recorded_by="test-fixture",
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             709             company_id=secon
                                                                                           d_company.company_id, softwa
                                                                                           re_use_start_jalali_year=140
                                                                                           4,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             710             software_use_sta
                                                                                           rt_jalali_month=1, software_
                                                                                           use_start_jalali_day=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             715
                                                                                           effective_jalali_year=1404,
                                                                                           effective_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             716
                                                                                           effective_jalali_day=1,
                                                                                           recorded_by="test-fixture",
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             801 def test_writer_persists_jal
                                                                                           ali_ytd_integer_fact_and_exa
                                                                                           ct_provenance(db):
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             815 def test_writer_rejects_impo
                                                                                           ssible_jalali_date_without_p
                                                                                           artial_rows(db):
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                             819     with pytest.raises(Canon
                                                                                           icalWriteError, match="JALAL
                                                                                           I_DATE_INVALID"):
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                            1268                 canonical_ta
                                                                                           rget_period_start_jalali=(14
                                                                                           04, 7, 1),
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                            1269                 canonical_ta
                                                                                           rget_period_end_jalali=(1404
                                                                                           , 9, 30),
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                            1274     assert share_audit["wind
                                                                                           ow_start_jalali"] == (1404,
                                                                                           7, 1)
D:\winprojects\analyzer\src\tests\test_canonical_writer.py                            1275     assert share_audit["wind
                                                                                           ow_end_jalali"] == (1404,
                                                                                           9, 30)
D:\winprojects\analyzer\src\tests\test_codal_extraction.py                              32         initial_share_effect
                                                                                           ive_jalali_date=(1404, 1,
                                                                                           1),
D:\winprojects\analyzer\src\tests\test_codal_extraction.py                              33         software_use_start_j
                                                                                           alali_date=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_company_csv_import.py                           162         assert preview.rows[
                                                                                           0].initial_share_effective_j
                                                                                           alali_date == (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_company_csv_import.py                           227             assert (observat
                                                                                           ion.effective_jalali_year, o
                                                                                           bservation.effective_jalali_
                                                                                           month,
D:\winprojects\analyzer\src\tests\test_company_csv_import.py                           228                     observat
                                                                                           ion.effective_jalali_day)
                                                                                           == (1404, 8, 20)
D:\winprojects\analyzer\src\tests\test_company_fiscal_calendar.py                       57         "initial_share_effec
                                                                                           tive_jalali_date": (1404,
                                                                                           1, 1),
D:\winprojects\analyzer\src\tests\test_company_fiscal_calendar.py                       58         "software_use_start_
                                                                                           jalali_date": (1405, 9, 29),
D:\winprojects\analyzer\src\tests\test_company_fiscal_calendar_ui.py                    51             initial_share_ef
                                                                                           fective_jalali_date=(1404,
                                                                                           1, 1),
D:\winprojects\analyzer\src\tests\test_company_fiscal_calendar_ui.py                    52             software_use_sta
                                                                                           rt_jalali_date=(1404, 1, 1),
D:\winprojects\analyzer\src\tests\test_company_fiscal_year.py                           13 def test_non_farvardin_start
                                                                                           _uses_previous_jalali_year_b
                                                                                           efore_start_month():
D:\winprojects\analyzer\src\tests\test_company_registration_ui.py                       70     ui.month_var = Value(com
                                                                                           pany_registration.JALALI_MON
                                                                                           TH_NAMES[0])
D:\winprojects\analyzer\src\tests\test_company_registration_ui.py                      101         assert (baseline.eff
                                                                                           ective_jalali_year, baseline
                                                                                           .effective_jalali_month,
D:\winprojects\analyzer\src\tests\test_company_registration_ui.py                      102                 baseline.eff
                                                                                           ective_jalali_day) ==
                                                                                           (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_company_registration_ui.py                      104         assert lifecycle.sof
                                                                                           tware_use_start_jalali_year
                                                                                           == 1404
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                 16     JalaliPeriod,
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                 40         period=period or
                                                                                           JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                250         period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                260         period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                292         period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                314         period=JalaliPeriod(
                                                                                           TemporalType.INSTANT,
                                                                                           (1404, 6, 31), (1404, 6,
                                                                                           31)),
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                332     assert submission.candid
                                                                                           ate.period_start_jalali ==
                                                                                           (1404, 6, 31)
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                333     assert submission.candid
                                                                                           ate.period_end_jalali ==
                                                                                           (1404, 6, 31)
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                520
                                                                                           period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                529
                                                                                           period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_adapter.py                                577
                                                                                           period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_canonical_ingestion_integration.py         34     JalaliPeriod,
D:\winprojects\analyzer\src\tests\test_excel_canonical_ingestion_integration.py         91             JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_canonical_input.py                         11     DimensionSelection,
                                                                                           DurationBasis,
                                                                                           JalaliPeriod, TemporalType,
D:\winprojects\analyzer\src\tests\test_excel_canonical_input.py                         27         source_scale=_approv
                                                                                           ed("fixture-scale"), period=
                                                                                           JalaliPeriod(temporal,
                                                                                           start, end, basis),
D:\winprojects\analyzer\src\tests\test_excel_canonical_input.py                         99 def test_rejects_missing_or_
                                                                                           invalid_period_and_jalali_ra
                                                                                           nge():
D:\winprojects\analyzer\src\tests\test_excel_canonical_input.py                        102     with pytest.raises(Candi
                                                                                           dateValidationError, match="
                                                                                           JALALI_DATE_INVALID"):
D:\winprojects\analyzer\src\tests\test_excel_catalog_mapping.py                          5 from src.ingestion.excel.can
                                                                                           onical_input import
                                                                                           DurationBasis,
                                                                                           JalaliPeriod, TemporalType
D:\winprojects\analyzer\src\tests\test_excel_catalog_mapping.py                         68         period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_excel_catalog_mapping.py                        221
                                                                                           period=JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_feed_profile_contract.py                         19         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_contract.py                         39         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_fx_ingestion.py                     52         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_fx_ingestion.py                     94
                                                                                           jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_feed_profile_fx_ingestion.py                    131
                                                                                           jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_feed_profile_market_ingestion.py                 59         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_market_ingestion.py                114     assert row.jalali_year
                                                                                           == 1403 and
                                                                                           row.jalali_month == 2 and
                                                                                           row.jalali_day == 10
D:\winprojects\analyzer\src\tests\test_feed_profile_market_ingestion.py                115     assert
                                                                                           row.source_jalali_date ==
                                                                                           "1403-02-10"
D:\winprojects\analyzer\src\tests\test_feed_profile_market_ingestion.py                153         jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_feed_profile_market_ingestion.py                175         jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_feed_profile_migration.py                        75
                                                                                           "calendar": "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_repository.py                       58         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_feed_profile_repository.py                       78         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_historical_v9_recovery_lineage.py                97         (10, "canonical_jala
                                                                                           li_excel_writer_after_legacy
                                                                                           _v9"),
D:\winprojects\analyzer\src\tests\test_historical_v9_recovery_lineage.py               100         (13, "valid_jalali_a
                                                                                           nd_derived_input_guards_afte
                                                                                           r_legacy_v9"),
D:\winprojects\analyzer\src\tests\test_historical_v9_recovery_lineage.py               113         (26, "market_daily_c
                                                                                           orrection_workflow_after_leg
                                                                                           acy_v9"),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                   1 """Tests for FX ingestion
                                                                                           (CHANGE-001 + CHANGE-006
                                                                                           Jalali date policy)."""
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  14 from src.ingestion.service
                                                                                           import FxRateInput,
                                                                                           ingest_fx_rates,
                                                                                           ingest_fx_xlsx
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  34     result =
                                                                                           ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  40
                                                                                           jalali_year=1403,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  41
                                                                                           jalali_month=1,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  42
                                                                                           jalali_day=15,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  48
                                                                                           jalali_year=1403,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  49
                                                                                           jalali_month=1,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  50
                                                                                           jalali_day=15,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  65         assert
                                                                                           r.jalali_year == 1403
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  66         assert
                                                                                           r.jalali_month == 1
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  67         assert r.jalali_day
                                                                                           == 15
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  71 def test_fx_replay_conflict_
                                                                                           does_not_overwrite_jalali(se
                                                                                           ssion):
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  72     r1 = ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  78
                                                                                           jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  79
                                                                                           jalali_month=2,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  80
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  88     r2 = ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  94
                                                                                           jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  95
                                                                                           jalali_month=2,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                  96
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 112     result =
                                                                                           ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 129     ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 135
                                                                                           jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 136
                                                                                           jalali_month=7,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 137
                                                                                           jalali_day=15,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 144         .filter_by(jalali_ye
                                                                                           ar=1404, jalali_month=7,
                                                                                           jalali_day=15,
                                                                                           rate_type="FREE_MARKET")
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 149         .filter_by(jalali_ye
                                                                                           ar=1404, jalali_month=7,
                                                                                           jalali_day=15,
                                                                                           rate_type="OPERATIONAL")
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 158     result =
                                                                                           ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 161             FxRateInput(rate
                                                                                           =Decimal("620000"),
                                                                                           rate_type="FREE_MARKET",
                                                                                           jalali_year=1404,
                                                                                           jalali_month=8,
                                                                                           jalali_day=1),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 162             FxRateInput(rate
                                                                                           =Decimal("440000"),
                                                                                           rate_type="OPERATIONAL",
                                                                                           jalali_year=1404,
                                                                                           jalali_month=8,
                                                                                           jalali_day=1),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 175     """jalali_month
                                                                                           independent of year — same
                                                                                           policy as market_daily."""
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 176     ingest_fx_rates(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 179             FxRateInput(rate
                                                                                           =Decimal("100"),
                                                                                           rate_type="FREE_MARKET",
                                                                                           jalali_year=1402,
                                                                                           jalali_month=2,
                                                                                           jalali_day=1),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 180             FxRateInput(rate
                                                                                           =Decimal("200"),
                                                                                           rate_type="FREE_MARKET",
                                                                                           jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=5),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 181             FxRateInput(rate
                                                                                           =Decimal("300"),
                                                                                           rate_type="FREE_MARKET",
                                                                                           jalali_year=1404,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 182             FxRateInput(rate
                                                                                           =Decimal("400"),
                                                                                           rate_type="FREE_MARKET",
                                                                                           jalali_year=1404,
                                                                                           jalali_month=12,
                                                                                           jalali_day=1),
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 187
                                                                                           .filter_by(jalali_month=2,
                                                                                           rate_type="FREE_MARKET")
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 188         .order_by(FXRate.jal
                                                                                           ali_year)
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 192     assert [r.jalali_year
                                                                                           for r in month2] == [1402,
                                                                                           1403, 1404]
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 227     free_row = session.query
                                                                                           (FXRate).filter_by(rate_type
                                                                                           ="FREE_MARKET",
                                                                                           jalali_day=5).one()
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 235     r_ops =
                                                                                           ingest_fx_rates(session,
                                                                                           [FxRateInput(
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 236
                                                                                           rate=Decimal("687390"),
                                                                                           rate_type="OPERATIONAL",
                                                                                           jalali_year=1404,
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 237         jalali_month=1,
                                                                                           jalali_day=5,
                                                                                           source="OPS_XLSX")])
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 241 def test_migration_6_adds_fx
                                                                                           _jalali_columns():
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 246     cols = {c["name"] for c
                                                                                           in inspect(engine).get_colum
                                                                                           ns("fx_rates")}
D:\winprojects\analyzer\src\tests\test_ingestion_fx.py                                 247     assert {"jalali_year",
                                                                                           "jalali_month",
                                                                                           "jalali_day"}.issubset(cols)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                 1 """Tests for OHLC ingestion
                                                                                           with Jalali components
                                                                                           (CHANGE-005)."""
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                13 from src.ingestion.service
                                                                                           import ingest_ohlc_csv,
                                                                                           _parse_jalali_components
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                25     # The mapped schema
                                                                                           already includes the Jalali
                                                                                           columns. Migration behavior
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                51 def test_parse_jalali_compon
                                                                                           ents():
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                52     assert _parse_jalali_com
                                                                                           ponents("1402-01-08") ==
                                                                                           (1402, 1, 8)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                53     assert _parse_jalali_com
                                                                                           ponents("1402/12/29") ==
                                                                                           (1402, 12, 29)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                54     assert _parse_jalali_com
                                                                                           ponents("bad") is None
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                55     assert _parse_jalali_com
                                                                                           ponents("1402-13-01") is
                                                                                           None  # invalid month
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                58 def test_ohlc_ingestion_skip
                                                                                           s_missing_and_malformed_jala
                                                                                           li_dates(session, tmp_path):
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                76     jalali_date,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                82     year, month, day =
                                                                                           jalali_date
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                86         jalali_year=year,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                87         jalali_month=month,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                                88         jalali_day=day,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               110     assert
                                                                                           selected.source_jalali_date
                                                                                           == (1403, 1, 8)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               124     assert
                                                                                           selected.source_jalali_date
                                                                                           == (1403, 1, 1)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               162     assert
                                                                                           selected.source_jalali_date
                                                                                           == (1402, 7, 30)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               166 def test_market_price_as_of_
                                                                                           accepts_valid_jalali_month_e
                                                                                           nd_and_leap_boundary(session
                                                                                           ):
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               184     assert selected_month_en
                                                                                           d.source_jalali_date ==
                                                                                           (1402, 6, 31)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               187     assert selected_leap_day
                                                                                           .source_jalali_date ==
                                                                                           (1403, 12, 30)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               203         jalali_year=None,
                                                                                           jalali_month=None,
                                                                                           jalali_day=None,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               208         jalali_year=0,
                                                                                           jalali_month=1,
                                                                                           jalali_day=2,
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               218     assert
                                                                                           selected.source_jalali_date
                                                                                           == (1403, 1, 3)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               222 def test_market_price_as_of_
                                                                                           rejects_duplicate_latest_jal
                                                                                           ali_observations(session):
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               225
                                                                                           session.execute(text("DROP
                                                                                           INDEX uq_market_daily_jalali
                                                                                           _identity"))
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               249     """jalali_month is
                                                                                           independent of year —
                                                                                           enables cross-year
                                                                                           same-month queries."""
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               266
                                                                                           .filter_by(jalali_month=2)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               267         .order_by(MarketDail
                                                                                           y.jalali_year)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               271     assert [r.jalali_year
                                                                                           for r in month2] == [1401,
                                                                                           1402, 1403]
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               273     month12 = session.query(
                                                                                           MarketDaily).filter_by(jalal
                                                                                           i_month=12).all()
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               275     assert
                                                                                           month12[0].jalali_year ==
                                                                                           1402
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               306     assert
                                                                                           selected.source_jalali_date
                                                                                           == (1402, 1, 9)
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               314 def test_migration_5_adds_ja
                                                                                           lali_columns():
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               316     # Simulate pre-v5
                                                                                           schema: create without
                                                                                           jalali columns via raw SQL
                                                                                           path
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               322     cols = {c["name"] for c
                                                                                           in inspect(engine).get_colum
                                                                                           ns("market_daily")}
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               323     assert "jalali_year" in
                                                                                           cols
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               324     assert "jalali_month"
                                                                                           in cols
D:\winprojects\analyzer\src\tests\test_ingestion_ohlc.py                               325     assert "jalali_day" in
                                                                                           cols
D:\winprojects\analyzer\src\tests\test_inspect_database_migration_state.py               6         (9, "canonical_jalal
                                                                                           i_excel_writer",
                                                                                           "2026-01-01"),
D:\winprojects\analyzer\src\tests\test_inspect_database_migration_state.py               9         (12, "valid_jalali_a
                                                                                           nd_derived_input_guards",
                                                                                           "2026-01-01"),
D:\winprojects\analyzer\src\tests\test_inspect_database_migration_state.py              28         (10, "canonical_jala
                                                                                           li_excel_writer_after_legacy
                                                                                           _v9", "2026-01-01"),
D:\winprojects\analyzer\src\tests\test_inspect_database_migration_state.py              31         (13, "valid_jalali_a
                                                                                           nd_derived_input_guards_afte
                                                                                           r_legacy_v9", "2026-01-01"),
D:\winprojects\analyzer\src\tests\test_inspect_database_migration_state.py              53         (9, "canonical_jalal
                                                                                           i_excel_writer",
                                                                                           "2026-01-01"),
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                                1 """Tests for the shared
                                                                                           Jalali date contract
                                                                                           (src/core/jalali.py)."""
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                                6 from src.core.jalali import
                                                                                           (
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                                7     JalaliDate,
                                                                                           is_valid_jalali_components,
                                                                                           jalali_date_at_utc_cutoff,
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                                8     jalali_day_number,
                                                                                           jalali_days_between,
                                                                                           validate_jalali_date,
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               10 from src.ingestion.common.pa
                                                                                           rsing import
                                                                                           parse_jalali_components
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               15 def test_valid_jalali_dates_
                                                                                           are_returned_unchanged(value
                                                                                           ):
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               16     assert
                                                                                           validate_jalali_date(value,
                                                                                           label="d") == value
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               24 def test_invalid_jalali_date
                                                                                           s_raise_value_error(value):
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               26
                                                                                           validate_jalali_date(value,
                                                                                           label="d")
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               31
                                                                                           validate_jalali_date((1405,
                                                                                           13, 1), label="my_label")
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               35     assert
                                                                                           queries.JalaliDate is
                                                                                           JalaliDate
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               37         parsed = parse_jalal
                                                                                           i_components(f"{y:04d}-{m:02
                                                                                           d}-{d:02d}")
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               38         assert (parsed is
                                                                                           not None) == is_valid_jalali
                                                                                           _components(y, m, d)
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               42 def test_jalali_ordinal_hand
                                                                                           les_month_and_nowruz_boundar
                                                                                           ies():
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               43     assert
                                                                                           jalali_days_between((1404,
                                                                                           1, 31), (1404, 2, 1)) == 1
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               44     assert
                                                                                           jalali_days_between((1403,
                                                                                           12, 30), (1404, 1, 1)) == 1
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               45     assert
                                                                                           jalali_days_between((1404,
                                                                                           12, 29), (1405, 1, 1)) == 1
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               48 def test_jalali_ordinal_acco
                                                                                           unts_for_leap_esfand():
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               49     assert
                                                                                           jalali_day_number((1400, 1,
                                                                                           1)) -
                                                                                           jalali_day_number((1399, 1,
                                                                                           1)) == 366
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               50     assert
                                                                                           jalali_days_between((1399,
                                                                                           12, 30), (1400, 1, 1)) == 1
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               56     assert jalali_date_at_ut
                                                                                           c_cutoff(before_midnight)
                                                                                           == (1403, 12, 30)
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               57     assert jalali_date_at_ut
                                                                                           c_cutoff(at_midnight) ==
                                                                                           (1404, 1, 1)
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               62         jalali_date_at_utc_c
                                                                                           utoff(datetime(2025, 3, 20,
                                                                                           20, 30))
D:\winprojects\analyzer\src\tests\test_jalali_contract.py                               67         queries._validate_ja
                                                                                           lali_date(value, label="d")
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                        7 from src.ingestion.market.co
                                                                                           rrection import
                                                                                           correct_market_daily
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       46
                                                                                           jalali_year=1403,
                                                                                           jalali_month=2,
                                                                                           jalali_day=10,
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       50             source_jalali_da
                                                                                           te="1403-02-10",
                                                                                           source_ticker="SAMAN",
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       67     correction =
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       84             text("UPDATE
                                                                                           market_daily SET
                                                                                           jalali_day=11 WHERE
                                                                                           market_data_id=:id"),
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       93
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                       99
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      105
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      115     correction =
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      122             text("UPDATE
                                                                                           market_daily_corrections
                                                                                           SET reason='rewritten'
                                                                                           WHERE correction_id=:id"),
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      128             text("DELETE
                                                                                           FROM
                                                                                           market_daily_corrections
                                                                                           WHERE correction_id=:id"),
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      138
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_daily_correction.py                      151
                                                                                           correct_market_daily(
D:\winprojects\analyzer\src\tests\test_market_fx_adapters.py                            89     assert any("invalid
                                                                                           Jalali date" in e for e in
                                                                                           result["errors"])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                     9 from src.ingestion.service
                                                                                           import FxRateInput,
                                                                                           ingest_fx_rates,
                                                                                           ingest_ohlc_csv
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                    46
                                                                                           jalali_year=1404,
                                                                                           jalali_month=1,
                                                                                           jalali_day=day,
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                    55         rows = session.query
                                                                                           (MarketDaily).order_by(Marke
                                                                                           tDaily.jalali_day).all()
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   126         assert session.query
                                                                                           (MarketDaily).filter_by(jala
                                                                                           li_day=1).one().close_price
                                                                                           == Decimal("100.00")
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   153         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("123456.78"),
                                                                                           fx("123456.78")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   161         replay =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("123456.78")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   169         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("123"), fx("0", day=2)])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   178         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("100"), fx("101")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   180         assert
                                                                                           ingest_fx_rates(session, [fx
                                                                                           ("100")]).records_inserted
                                                                                           == 1
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   182         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("101"), fx("200",
                                                                                           day=2)])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   191         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("100", rate_type="EXCHAN
                                                                                           GE_CENTER")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   210         result =
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("123"), fx("456",
                                                                                           day=2)])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   222
                                                                                           ingest_fx_rates(session,
                                                                                           [fx("123")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   231         first = ingest_fx_ra
                                                                                           tes(first_session,
                                                                                           [fx("123")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   234         replay = ingest_fx_r
                                                                                           ates(second_session,
                                                                                           [fx("123")])
D:\winprojects\analyzer\src\tests\test_market_fx_atomic_ingestion.py                   237         conflict = ingest_fx
                                                                                           _rates(third_session,
                                                                                           [fx("124")])
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                         7 from src.preflight import
                                                                                           market_fx_jalali_query as
                                                                                           query
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        14         "CREATE TABLE
                                                                                           market_daily ("
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        15         "market_data_id
                                                                                           INTEGER, jalali_year
                                                                                           INTEGER, jalali_month
                                                                                           INTEGER"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        16         + (", jalali_day
                                                                                           INTEGER" if
                                                                                           include_market_day else "")
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        21             "CREATE TABLE
                                                                                           fx_rates ("
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        22             "fx_rate_id
                                                                                           INTEGER, jalali_year
                                                                                           INTEGER, jalali_month
                                                                                           INTEGER, "
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        23             f"jalali_day
                                                                                           {fx_declared}, rate_date
                                                                                           TEXT)"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        32         "INSERT INTO
                                                                                           market_daily VALUES (?, ?,
                                                                                           ?, ?)",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                        41         "INSERT INTO
                                                                                           fx_rates VALUES (?, ?, ?,
                                                                                           ?, ?)",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       102             "reason_code":
                                                                                           "JALALI_TUPLE_INCOMPLETE",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       121             "reason_code":
                                                                                           "JALALI_TUPLE_INCOMPLETE",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       146 def test_c06_fx_valid_jalali
                                                                                           _dates_are_compliant() ->
                                                                                           None:
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       175             {"row_key": 31,
                                                                                           "reason_code":
                                                                                           "JALALI_DATE_INVALID",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       177             {"row_key": 32,
                                                                                           "reason_code":
                                                                                           "JALALI_DATE_INVALID",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       179             {"row_key": 33,
                                                                                           "reason_code":
                                                                                           "JALALI_DATE_INVALID",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       181             {"row_key": 34,
                                                                                           "reason_code":
                                                                                           "JALALI_DATE_INVALID",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       196         assert result["table
                                                                                           s"][0]["violations"][0]["rea
                                                                                           son_code"] ==
                                                                                           "JALALI_DATE_INVALID"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       229             "reason_code": "
                                                                                           JALALI_COMPONENT_TYPE_INVALI
                                                                                           D",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       274                 if
                                                                                           table_name ==
                                                                                           "market_daily":
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       283                 if
                                                                                           table_name ==
                                                                                           "market_daily":
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       334             "INSERT INTO
                                                                                           market_daily VALUES (1,
                                                                                           1403, 1, 1)",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       335             "UPDATE
                                                                                           market_daily SET
                                                                                           jalali_year=1404",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       336             "DELETE FROM
                                                                                           market_daily",
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       346         assert
                                                                                           connection.execute("SELECT
                                                                                           COUNT(*) FROM market_daily")
                                                                                           .fetchone()[0] == 1
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       353         query.run_synthetic_
                                                                                           market_fx_jalali_query("SELE
                                                                                           CT 1"),
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       361         query.run_synthetic_
                                                                                           market_fx_jalali_query(datab
                                                                                           ase_path="owner.db"),
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       373             query.run_synthe
                                                                                           tic_market_fx_jalali_query(c
                                                                                           onnection=connection),
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       388     result = query.run_synth
                                                                                           etic_market_fx_jalali_query(
                                                                                           )
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       395         "market_daily",
                                                                                           "fx_rates"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       405             "CREATE TABLE
                                                                                           market_daily
                                                                                           (market_data_id INTEGER, "
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       406             "jalali_year
                                                                                           INTEGER, jalali_month
                                                                                           INTEGER, jalali_day
                                                                                           INTEGER)"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       409             "CREATE TABLE
                                                                                           fx_rates (fx_rate_id
                                                                                           INTEGER, jalali_year
                                                                                           INTEGER, "
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       410             "jalali_month
                                                                                           INTEGER, jalali_day
                                                                                           INTEGER)"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       434         "stmt.market_fx_jala
                                                                                           li_current_state.v1"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       437         "market_daily",
                                                                                           "fx_rates"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       443         query._QUERY_ALLOWLI
                                                                                           ST[(query.QUERY_ID, query.QU
                                                                                           ERY_VERSION)]["statements"][
                                                                                           "market_daily"] = "SELECT 1"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       449             "CREATE TABLE
                                                                                           market_daily
                                                                                           (market_data_id INTEGER, "
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       450             "jalali_year
                                                                                           INTEGER, jalali_month
                                                                                           INTEGER, jalali_day
                                                                                           INTEGER)"
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       453             "CREATE TABLE
                                                                                           fx_rates (fx_rate_id
                                                                                           INTEGER, jalali_year
                                                                                           INTEGER, "
D:\winprojects\analyzer\src\tests\test_market_fx_jalali_query.py                       454             "jalali_month
                                                                                           INTEGER, jalali_day
                                                                                           INTEGER)"
D:\winprojects\analyzer\src\tests\test_market_fx_preflight.py                           28 def test_valid_market_daily(
                                                                                           tmp_path):
D:\winprojects\analyzer\src\tests\test_market_fx_preflight.py                           37 def test_invalid_jalali_date
                                                                                           (tmp_path):
D:\winprojects\analyzer\src\tests\test_market_fx_preflight.py                           39     assert any(x["code"] ==
                                                                                           "INVALID_JALALI_DATE" for x
                                                                                           in r["issues"])
D:\winprojects\analyzer\src\tests\test_market_fx_preflight.py                          125     assert
                                                                                           "INVALID_JALALI_DATE" in
                                                                                           codes and "INVALID_NUMERIC"
                                                                                           in codes
D:\winprojects\analyzer\src\tests\test_market_history_query.py                           4 ``select_market_history_as_o
                                                                                           f``: Jalali as-of boundary,
                                                                                           deterministic ordering,
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          45         jalali_year=year,
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          46         jalali_month=month,
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          47         jalali_day=day,
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          63     assert [obs.jalali_date
                                                                                           for obs in history] == [
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          84     assert [obs.jalali_date
                                                                                           for obs in history] ==
                                                                                           [(1405, 2, 10), on_boundary]
D:\winprojects\analyzer\src\tests\test_market_history_query.py                          96     assert [obs.jalali_date
                                                                                           for obs in history] ==
                                                                                           [(1405, 1, 29), (1405, 2,
                                                                                           3)]
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         124 def test_history_excludes_le
                                                                                           gacy_rows_without_complete_j
                                                                                           alali_date(history_session):
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         132         MarketDaily(company_
                                                                                           id=company_id,
                                                                                           jalali_year=1405,
                                                                                           jalali_month=2, close_price=
                                                                                           Decimal("51.00")),
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         139     assert [obs.jalali_date
                                                                                           for obs in history] ==
                                                                                           [(1405, 2, 1)]
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         177
                                                                                           session.execute(text("DROP
                                                                                           INDEX uq_market_daily_jalali
                                                                                           _identity"))
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         191
                                                                                           session.execute(text("DROP
                                                                                           INDEX uq_market_daily_jalali
                                                                                           _identity"))
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         201     assert [obs.jalali_date
                                                                                           for obs in history] ==
                                                                                           [(1405, 2, 1)]
D:\winprojects\analyzer\src\tests\test_market_history_query.py                         204 # (1405, 13, 1) and (1405,
                                                                                           2, 0) rely on the shared
                                                                                           Jalali validator, whose
                                                                                           parser
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      24             "(company_id,sof
                                                                                           tware_use_start_jalali_year,
                                                                                           software_use_start_jalali_mo
                                                                                           nth,"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      25             "software_use_st
                                                                                           art_jalali_day) VALUES
                                                                                           (901,1405,9,28)"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      29             "(company_id,sha
                                                                                           res_outstanding,effective_ja
                                                                                           lali_year,effective_jalali_m
                                                                                           onth,"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      30             "effective_jalal
                                                                                           i_day,recorded_by,change_rea
                                                                                           son) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      34             "SELECT effectiv
                                                                                           e_jalali_year,effective_jala
                                                                                           li_month,effective_jalali_da
                                                                                           y "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      45                 "(company_id
                                                                                           ,shares_outstanding,effectiv
                                                                                           e_jalali_year,effective_jala
                                                                                           li_month,"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                      46                 "effective_j
                                                                                           alali_day,recorded_by,change
                                                                                           _reason) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     125             "INSERT INTO mar
                                                                                           ket_daily(company_id,jalali_
                                                                                           year,jalali_month,jalali_day
                                                                                           ) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     129     with
                                                                                           pytest.raises(RuntimeError,
                                                                                           match="invalid or
                                                                                           incomplete Jalali date data
                                                                                           in market_daily"):
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     132         assert connection.ex
                                                                                           ecute(text("SELECT
                                                                                           jalali_day FROM market_daily
                                                                                           ")).scalar_one() == 31
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     142 def test_migration12_accepts
                                                                                           _real_jalali_dates(migrated_
                                                                                           db, year, month, day):
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     145             "INSERT INTO mar
                                                                                           ket_daily(company_id,jalali_
                                                                                           year,jalali_month,jalali_day
                                                                                           ) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     159                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     169     year_expression = migrat
                                                                                           ion_runner._sqlite_jalali_da
                                                                                           te_valid(
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     186                 f"Jalali
                                                                                           leap-year mismatch for
                                                                                           {year}: "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     193             "INSERT INTO mar
                                                                                           ket_daily(company_id,jalali_
                                                                                           year,jalali_month,jalali_day
                                                                                           ) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     199                     "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     205     ("market_daily",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     206      "INSERT INTO market_dai
                                                                                           ly(company_id,jalali_year,ja
                                                                                           lali_month,jalali_day)
                                                                                           VALUES (501,1404,1,1)",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     207      "UPDATE market_daily
                                                                                           SET jalali_month=7,jalali_da
                                                                                           y=31 WHERE company_id=501"),
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     208     ("fx_rates",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     209      "INSERT INTO fx_rates(j
                                                                                           alali_year,jalali_month,jala
                                                                                           li_day,currency_from,currenc
                                                                                           y_to,rate,rate_type) VALUES
                                                                                           (1404,1,1,'USD','IRR',1,'FRE
                                                                                           E_MARKET')",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     210      "UPDATE fx_rates SET ja
                                                                                           lali_month=7,jalali_day=31
                                                                                           WHERE fx_rate_id=1"),
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     215      "INSERT INTO canonical_
                                                                                           share_observations(company_i
                                                                                           d,shares_outstanding,effecti
                                                                                           ve_jalali_year,effective_jal
                                                                                           ali_month,effective_jalali_d
                                                                                           ay,recorded_by,change_reason
                                                                                           ) VALUES (503,10,1404,1,1,'t
                                                                                           est-operator','Jalali guard
                                                                                           fixture')",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     216      "UPDATE canonical_share
                                                                                           _observations SET effective_
                                                                                           jalali_month=7,effective_jal
                                                                                           ali_day=31 WHERE
                                                                                           share_observation_id=1"),
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     218      "INSERT INTO company_so
                                                                                           ftware_lifecycle(company_id,
                                                                                           software_use_start_jalali_ye
                                                                                           ar,software_use_start_jalali
                                                                                           _month,software_use_start_ja
                                                                                           lali_day) VALUES
                                                                                           (504,1404,1,1)",
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     219      "UPDATE
                                                                                           company_software_lifecycle
                                                                                           SET software_use_start_jalal
                                                                                           i_month=7,software_use_start
                                                                                           _jalali_day=31 WHERE
                                                                                           company_id=504"),
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     221 def test_direct_sql_insert_a
                                                                                           nd_update_guards_cover_each_
                                                                                           jalali_table(
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     226         # independently
                                                                                           checked by the Jalali
                                                                                           INSERT/UPDATE guards.
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     230                 "(company_id
                                                                                           ,software_use_start_jalali_y
                                                                                           ear,"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     231                 "software_us
                                                                                           e_start_jalali_month,softwar
                                                                                           e_use_start_jalali_day) "
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     258             "INSERT INTO mar
                                                                                           ket_daily(company_id,jalali_
                                                                                           year,jalali_month,jalali_day
                                                                                           ) VALUES (601,1404,1,1)"
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     268         assert connection.ex
                                                                                           ecute(text("SELECT COUNT(*)
                                                                                           FROM market_daily WHERE comp
                                                                                           any_id=601")).scalar_one()
                                                                                           == 1
D:\winprojects\analyzer\src\tests\test_migration_12_constraints.py                     287     assert "trg_market_jalal
                                                                                           i_valid_insert" in triggers
D:\winprojects\analyzer\src\tests\test_period_assignment.py                              5 from src.ingestion.excel.can
                                                                                           onical_input import
                                                                                           CanonicalInputSpec,
                                                                                           DurationBasis,
                                                                                           JalaliPeriod, TemporalType
D:\winprojects\analyzer\src\tests\test_period_assignment.py                             15 def _period(year: int,
                                                                                           end_month: int, end_day:
                                                                                           int = 31) -> JalaliPeriod:
D:\winprojects\analyzer\src\tests\test_period_assignment.py                             16     return JalaliPeriod(
D:\winprojects\analyzer\src\tests\test_period_assignment.py                             24 def _spec(period:
                                                                                           JalaliPeriod | None = None)
                                                                                           -> CanonicalInputSpec:
D:\winprojects\analyzer\src\tests\test_period_assignment.py                             31 def _group(group_id: str,
                                                                                           coordinates: tuple[str,
                                                                                           ...], period: JalaliPeriod
                                                                                           | None = None) ->
                                                                                           PeriodAssignmentGroup:
D:\winprojects\analyzer\src\tests\test_rehearse_sqlite_migration_candidate.py           83         13, "valid_jalali_an
                                                                                           d_derived_input_guards_after
                                                                                           _legacy_v9"
D:\winprojects\analyzer\src\tests\test_report_import_ui.py                             112 def test_report_import_draft
                                                                                           _builds_explicit_revision_me
                                                                                           tadata_and_jalali_period():
D:\winprojects\analyzer\src\tests\test_report_import_ui.py                             171 def test_report_import_draft
                                                                                           _rejects_invalid_jalali_cale
                                                                                           ndar_date():
D:\winprojects\analyzer\src\tests\test_report_import_ui.py                             186     assert error.value.code
                                                                                           == "JALALI_DATE_INVALID"
D:\winprojects\analyzer\src\tests\test_report_type_contract.py                         121
                                                                                           period_start_jalali=(1404,
                                                                                           1, 1),
D:\winprojects\analyzer\src\tests\test_report_type_contract.py                         122
                                                                                           period_end_jalali=(1404, 3,
                                                                                           31),
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      202 @pytest.mark.parametrize("ta
                                                                                           ble", ["market_daily",
                                                                                           "fx_rates"])
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      203 def test_jalali_guards_rejec
                                                                                           t_invalid_direct_sql_insert_
                                                                                           and_update(
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      213         if table ==
                                                                                           "market_daily":
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      215                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      219                 "UPDATE
                                                                                           market_daily SET jalali_mont
                                                                                           h=7,jalali_day=31 WHERE
                                                                                           company_id=8001"
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      222                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      226                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      230                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      234                 "UPDATE
                                                                                           market_daily SET
                                                                                           jalali_month=NULL WHERE
                                                                                           company_id=8001"
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      237                 "INSERT
                                                                                           INTO market_daily(company_id
                                                                                           ,jalali_year,jalali_month,ja
                                                                                           lali_day) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      242                 "INSERT
                                                                                           INTO fx_rates(jalali_year,ja
                                                                                           lali_month,jalali_day,curren
                                                                                           cy_from,currency_to,rate,rat
                                                                                           e_type) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      246                 "UPDATE
                                                                                           fx_rates SET jalali_month=7,
                                                                                           jalali_day=31 WHERE
                                                                                           fx_rate_id=1"
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      249                 "INSERT
                                                                                           INTO fx_rates(jalali_year,ja
                                                                                           lali_month,jalali_day,curren
                                                                                           cy_from,currency_to,rate,rat
                                                                                           e_type) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      253                 "INSERT
                                                                                           INTO fx_rates(jalali_year,ja
                                                                                           lali_month,jalali_day,curren
                                                                                           cy_from,currency_to,rate,rat
                                                                                           e_type) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      257                 "INSERT
                                                                                           INTO fx_rates(jalali_year,ja
                                                                                           lali_month,jalali_day,curren
                                                                                           cy_from,currency_to,rate,rat
                                                                                           e_type) "
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      261                 "UPDATE
                                                                                           fx_rates SET
                                                                                           jalali_month=NULL WHERE
                                                                                           fx_rate_id=1"
D:\winprojects\analyzer\src\tests\test_schema_integrity_parity.py                      264                 "INSERT
                                                                                           INTO fx_rates(jalali_year,ja
                                                                                           lali_month,jalali_day,curren
                                                                                           cy_from,currency_to,rate,rat
                                                                                           e_type) "
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              82             lifecycle.softwa
                                                                                           re_use_start_jalali_year,
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              83             lifecycle.softwa
                                                                                           re_use_start_jalali_month,
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              84             lifecycle.softwa
                                                                                           re_use_start_jalali_day,
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              97             observation.effe
                                                                                           ctive_jalali_year,
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              98             observation.effe
                                                                                           ctive_jalali_month,
D:\winprojects\analyzer\src\tests\test_share_history_ui.py                              99             observation.effe
                                                                                           ctive_jalali_day,
D:\winprojects\analyzer\src\tests\test_sqlite_migration_safety.py                      188             "VALUES (13,'val
                                                                                           id_jalali_and_derived_input_
                                                                                           guards_after_legacy_v9','now
                                                                                           ')"
D:\winprojects\analyzer\src\tests\test_sqlite_migration_safety.py                      221         (13, "valid_jalali_a
                                                                                           nd_derived_input_guards_afte
                                                                                           r_legacy_v9"),
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                     42     market_cols =
                                                                                           {c["name"] for c in inspect(
                                                                                           engine).get_columns("market_
                                                                                           daily")}
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                     43     assert {"jalali_year",
                                                                                           "jalali_month", "jalali_day"
                                                                                           }.issubset(market_cols)
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                     44     fx_cols = {c["name"]
                                                                                           for c in inspect(engine).get
                                                                                           _columns("fx_rates")}
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                     45     assert {"jalali_year",
                                                                                           "jalali_month", "jalali_day"
                                                                                           }.issubset(fx_cols)
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                    168             (10, "canonical_
                                                                                           jalali_excel_writer_after_le
                                                                                           gacy_v9"),
D:\winprojects\analyzer\src\tests\test_stage1_database_integrity.py                    171             (13, "valid_jala
                                                                                           li_and_derived_input_guards_
                                                                                           after_legacy_v9"),
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                  96         software_use_start_j
                                                                                           alali_year=1403,
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                  97         software_use_start_j
                                                                                           alali_month=1,
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                  98         software_use_start_j
                                                                                           alali_day=1,
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                 103
                                                                                           effective_jalali_year=1403,
                                                                                           effective_jalali_month=1,
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                 104
                                                                                           effective_jalali_day=1,
                                                                                           recorded_by="test-fixture",
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                 133         "fx_rates",
                                                                                           "fx_conversion_rules",
                                                                                           "market_daily",
                                                                                           "share_count_history",
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                 267 def test_market_daily_allows
                                                                                           _missing_adjusted_close_and_
                                                                                           keeps_source(db_session):
D:\winprojects\analyzer\src\tests\test_stage1_rules.py                                 388     assert "market_daily"
                                                                                           not in inspect(migration_eng
                                                                                           ine).get_table_names()
D:\winprojects\analyzer\src\tests\test_stage5_forecast.py                             2376         rate=_FX_NEW_RATE,
                                                                                           source="fx_rates_table",
                                                                                           confidence="HIGH")
D:\winprojects\analyzer\src\tests\test_stage5_forecast.py                             2378     assert result.assumption
                                                                                           s["operational_fx_source"]
                                                                                           == "fx_rates_table"
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                     3 Unlike ``test_jalali_orchest
                                                                                           ration_passes_stage7_result_
                                                                                           to_stage9`` these tests
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                     4 do NOT monkeypatch ``calcula
                                                                                           te_valuation_as_of_jalali``:
                                                                                            the real
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                    93         as_of_date=AS_OF,
                                                                                           # Jalali (year, month,
                                                                                           day); not an execution
                                                                                           timestamp
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   105         jalali_year=year,
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   106         jalali_month=month,
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   107         jalali_day=day,
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   115     return decision_service.
                                                                                           calculate_decision_as_of_jal
                                                                                           ali(
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   155     assert
                                                                                           observation["calendar"] ==
                                                                                           "JALALI"
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   156     assert observation["as_o
                                                                                           f_jalali_date"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   157     assert observation["sour
                                                                                           ce_jalali_date"] == (1405,
                                                                                           2, 10)
D:\winprojects\analyzer\src\tests\test_stage789_service_interface.py                   215     assert result.valuation.
                                                                                           metadata["market_price_obser
                                                                                           vation"]["source_jalali_date
                                                                                           "] == (1405, 2, 10)
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              15 from src.valuation.service
                                                                                           import MarketPriceUnavailabl
                                                                                           eError, calculate_valuation_
                                                                                           as_of_jalali
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              33 def test_jalali_service_uses
                                                                                           _selected_price_and_preserve
                                                                                           s_provenance(market_session)
                                                                                           :
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              37         jalali_year=1405,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              38         jalali_month=2,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              39         jalali_day=10,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              46     result = calculate_valua
                                                                                           tion_as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              57         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              58
                                                                                           "as_of_jalali_date": (1405,
                                                                                           2, 11),
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              59
                                                                                           "source_jalali_date":
                                                                                           (1405, 2, 10),
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              69 def test_jalali_service_sele
                                                                                           cts_latest_eligible_price_an
                                                                                           d_reports_actual_date(market
                                                                                           _session):
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              74
                                                                                           jalali_year=1405,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              75             jalali_month=2,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              76             jalali_day=9,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              81
                                                                                           jalali_year=1405,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              82             jalali_month=2,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              83             jalali_day=10,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              90
                                                                                           jalali_year=1405,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              91             jalali_month=2,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              92             jalali_day=12,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                              98     result = calculate_valua
                                                                                           tion_as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             104     assert observation["sour
                                                                                           ce_jalali_date"] == (1405,
                                                                                           2, 10)
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             111 def test_jalali_service_does
                                                                                           _not_alert_for_same_day_pric
                                                                                           e(market_session):
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             115         jalali_year=1405,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             116         jalali_month=2,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             117         jalali_day=11,
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             122     result = calculate_valua
                                                                                           tion_as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             127     assert observation["sour
                                                                                           ce_jalali_date"] == observat
                                                                                           ion["as_of_jalali_date"]
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             132 def test_jalali_service_fail
                                                                                           s_closed_without_eligible_ob
                                                                                           servation(market_session):
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             135         calculate_valuation_
                                                                                           as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             140 def test_jalali_service_reje
                                                                                           cts_forecast_from_another_co
                                                                                           mpany(market_session):
D:\winprojects\analyzer\src\tests\test_stage7_valuation.py                             143         calculate_valuation_
                                                                                           as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                  9 from src.core.jalali import
                                                                                           JalaliDate
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                 27     """Synthetic, strictly
                                                                                           increasing, always-valid
                                                                                           Jalali date labels.
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                 29     Twelve months of 29
                                                                                           days (valid in every Jalali
                                                                                           month and year). These are
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                 37 # Jalali as-of date of the
                                                                                           259th observation produced
                                                                                           by ``rows`` (index 258).
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                 44         {"jalali_date":
                                                                                           jd(start_index + i),
                                                                                           "close": price,
                                                                                           "adjusted_close": price,
                                                                                           "volume": volume, "value":
                                                                                           value}
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                112
                                                                                           data.append({"jalali_date":
                                                                                           FUTURE, "close": 100000.0,
                                                                                           "adjusted_close": 100000.0,
                                                                                           "volume": 1.0, "value":
                                                                                           1.0})
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                186 # --- Jalali date contract -
                                                                                           ----------------------------
                                                                                           --------------------
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                192     assert on_boundary.metad
                                                                                           ata["latest_observation_jala
                                                                                           li_date"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                196     assert day_before.metada
                                                                                           ta["latest_observation_jalal
                                                                                           i_date"] == jd(257)
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                203
                                                                                           data.append({"jalali_date":
                                                                                           later, "close": 1e9,
                                                                                           "adjusted_close": 1e9,
                                                                                           "volume": 1.0, "value":
                                                                                           1.0})
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                205     assert result.metadata["
                                                                                           latest_observation_jalali_da
                                                                                           te"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                211     data = [{"jalali_date":
                                                                                           d, "close": 1.0} for d in
                                                                                           dates]
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                214     assert
                                                                                           [r["jalali_date"] for r in
                                                                                           kept] == [(1404, 11, 30),
                                                                                           (1404, 12, 29), (1405, 1,
                                                                                           1)]
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                223     assert
                                                                                           result.metadata["calendar"]
                                                                                           == "JALALI"
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                232 INVALID_JALALI_DATES = [
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                251 @pytest.mark.parametrize("ba
                                                                                           d_date",
                                                                                           INVALID_JALALI_DATES,
                                                                                           ids=repr)
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                259 @pytest.mark.parametrize("ba
                                                                                           d_date",
                                                                                           INVALID_JALALI_DATES,
                                                                                           ids=repr)
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                262     data[10] =
                                                                                           dict(data[10],
                                                                                           jalali_date=bad_date)
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                270     del
                                                                                           missing[3]["jalali_date"]
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                271     with
                                                                                           pytest.raises(ValueError,
                                                                                           match="jalali_date"):
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                285 def test_duplicate_jalali_da
                                                                                           tes_raise_value_error():
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                294
                                                                                           data.append({"jalali_date":
                                                                                           FUTURE, "close": 1.0,
                                                                                           "adjusted_close": 1.0})
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                295
                                                                                           data.append({"jalali_date":
                                                                                           FUTURE, "close": 2.0,
                                                                                           "adjusted_close": 2.0})
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                311     assert
                                                                                           [r["jalali_date"] for r in
                                                                                           prepared] == [jd(i) for i
                                                                                           in range(259)]
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                321 def test_benchmark_uses_the_
                                                                                           same_jalali_cutoff():
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                330         {"jalali_date":
                                                                                           FUTURE, "close": 1.0,
                                                                                           "adjusted_close": 1.0,
                                                                                           "volume": 1.0, "value": 1.0}
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                345     assert MarketEngine._pre
                                                                                           pare_rows(benchmark, AS_OF,
                                                                                           True)[-1]["jalali_date"] ==
                                                                                           AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                352     bad_date[2] =
                                                                                           dict(bad_date[2],
                                                                                           jalali_date=(1405, 13, 1))
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                426 def test_result_as_of_date_i
                                                                                           s_the_requested_jalali_date(
                                                                                           ):
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                431     assert
                                                                                           result.metadata["calendar"]
                                                                                           == "JALALI"
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                432     assert result.metadata["
                                                                                           as_of_jalali_date"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                433     assert result.metadata["
                                                                                           latest_observation_jalali_da
                                                                                           te"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                438     assert earlier.metadata[
                                                                                           "latest_observation_jalali_d
                                                                                           ate"] == jd(200)
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                453 def test_market_signal_resul
                                                                                           t_as_of_date_is_typed_as_jal
                                                                                           ali_date():
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                454     assert get_type_hints(Ma
                                                                                           rketSignalResult)["as_of_dat
                                                                                           e"] == JalaliDate
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                455     assert get_type_hints(Ma
                                                                                           rketSignalResult)["calculati
                                                                                           on_timestamp"] != JalaliDate
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                481         {"jalali_date":
                                                                                           jd(i * 3), "close": p,
                                                                                           "adjusted_close": p,
                                                                                           "volume": 1000.0, "value":
                                                                                           100000.0}
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                677             "jalali_date":
                                                                                           jd(i),
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                737     valid.append({"jalali_da
                                                                                           te": jd(21), "close": None,
                                                                                           "adjusted_close": None})
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                748 # ``schema._number`` /
                                                                                           ``schema._price`` helpers.
                                                                                           Dates are valid Jalali
                                                                                           tuples,
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                749 # ``AS_OF`` is a valid
                                                                                           Jalali as-of date, and the
                                                                                           benchmark kwargs are the
                                                                                           real
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                792     "jalali_date": FUTURE,
D:\winprojects\analyzer\src\tests\test_stage8_market.py                                997             "jalali_date":
                                                                                           jd(i),
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                          1 """Tests for the Stage 8
                                                                                           database adapter (history
                                                                                           query -> Jalali engine rows
                                                                                           -> engine).
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         19 from src.market.service
                                                                                           import analyze_market_as_of_
                                                                                           jalali, market_history_to_en
                                                                                           gine_rows
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         25     """Synthetic
                                                                                           always-valid, strictly
                                                                                           increasing Jalali labels
                                                                                           (29-day months)."""
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         54         jalali_year=year,
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         55         jalali_month=month,
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         56         jalali_day=day,
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         73         market_data_id=1,
                                                                                           company_id=company_id,
                                                                                           jalali_date=date,
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         82 def test_adapter_runs_real_q
                                                                                           uery_into_engine_with_jalali
                                                                                           _as_of(db):
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         86     result = analyze_market_
                                                                                           as_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         92     assert
                                                                                           result.metadata["calendar"]
                                                                                           == "JALALI"
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         93     assert result.metadata["
                                                                                           as_of_jalali_date"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                         94     assert result.metadata["
                                                                                           latest_observation_jalali_da
                                                                                           te"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        108     analyze_market_as_of_jal
                                                                                           ali(session, company_id,
                                                                                           jd(28))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        119     on_boundary = analyze_ma
                                                                                           rket_as_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        120     assert on_boundary.metad
                                                                                           ata["latest_observation_jala
                                                                                           li_date"] == AS_OF
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        123     day_before = analyze_mar
                                                                                           ket_as_of_jalali(session,
                                                                                           company_id, jd(257))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        124     assert day_before.metada
                                                                                           ta["latest_observation_jalal
                                                                                           i_date"] == jd(257)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        132     early = analyze_market_a
                                                                                           s_of_jalali(session,
                                                                                           company_id, (1403, 1, 1))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        136     nothing = analyze_market
                                                                                           _as_of_jalali(session,
                                                                                           other_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        146     first = analyze_market_a
                                                                                           s_of_jalali(session,
                                                                                           first_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        147     second = analyze_market_
                                                                                           as_of_jalali(session,
                                                                                           second_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        171     assert
                                                                                           [full["jalali_date"],
                                                                                           sparse["jalali_date"]] ==
                                                                                           [(1405, 2, 1), (1405, 2, 2)]
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        172     assert [obs.jalali_date
                                                                                           for obs in history] ==
                                                                                           [full["jalali_date"],
                                                                                           sparse["jalali_date"]]
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        184     assert all(isinstance(ro
                                                                                           w["jalali_date"], tuple)
                                                                                           for row in (full, sparse))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        193     result = analyze_market_
                                                                                           as_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        203
                                                                                           session.execute(text("DROP
                                                                                           INDEX uq_market_daily_jalali
                                                                                           _identity"))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        208         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, jd(28))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        215         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, bad_date)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        223         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, (1405, 2, 11))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        231         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, (1405, 2, 11))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        234 def test_adapter_benchmarks_
                                                                                           use_the_same_jalali_cutoff(d
                                                                                           b):
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        238         {"jalali_date":
                                                                                           jd(i), "close": float(i +
                                                                                           1), "adjusted_close":
                                                                                           float(i + 1)} for i in
                                                                                           range(259)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        240     baseline =
                                                                                           analyze_market_as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        245     poisoned = benchmark +
                                                                                           [{"jalali_date": (1405, 1,
                                                                                           1), "close": 1.0,
                                                                                           "adjusted_close": 1.0}]
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        246     result =
                                                                                           analyze_market_as_of_jalali(
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        251     missing = analyze_market
                                                                                           _as_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        265     first = analyze_market_a
                                                                                           s_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        266     second = analyze_market_
                                                                                           as_of_jalali(session,
                                                                                           company_id, AS_OF)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        324         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, jd(2))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        333         {"jalali_date":
                                                                                           jd(i), "close": float(i +
                                                                                           1), "adjusted_close":
                                                                                           float(i + 1)} for i in
                                                                                           range(259)
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        337         analyze_market_as_of
                                                                                           _jalali(session,
                                                                                           company_id, AS_OF,
                                                                                           **{which: benchmark})
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        343     benchmark =
                                                                                           [{"jalali_date": jd(i),
                                                                                           "close": float(i + 1),
                                                                                           "adjusted_close":
                                                                                           float("inf")} for i in
                                                                                           range(5)]
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        345         analyze_market_as_of
                                                                                           _jalali(session, other_id,
                                                                                           AS_OF, **{which: benchmark})
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        351     zero = analyze_market_as
                                                                                           _of_jalali(session,
                                                                                           company_id, jd(2))
D:\winprojects\analyzer\src\tests\test_stage8_market_service.py                        355     missing = analyze_market
                                                                                           _as_of_jalali(session,
                                                                                           company_id, jd(2))
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                               53         as_of_date=(1405,
                                                                                           2, 11),  # Jalali (year,
                                                                                           month, day) market as-of
                                                                                           date
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                               73 def test_jalali_orchestratio
                                                                                           n_passes_stage7_result_to_st
                                                                                           age9(monkeypatch):
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                               83         "calculate_valuation
                                                                                           _as_of_jalali",
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                               98     result = decision_servic
                                                                                           e.calculate_decision_as_of_j
                                                                                           alali(
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                              101
                                                                                           as_of_jalali_date=(1405, 2,
                                                                                           11),
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                              115 def test_jalali_orchestratio
                                                                                           n_rejects_mismatched_fundame
                                                                                           ntal_and_market_identity(mon
                                                                                           keypatch):
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                              119     monkeypatch.setattr(deci
                                                                                           sion_service, "calculate_val
                                                                                           uation_as_of_jalali",
                                                                                           stage7_must_not_run)
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                              125         decision_service.cal
                                                                                           culate_decision_as_of_jalali
                                                                                           (
D:\winprojects\analyzer\src\tests\test_stage9_decision.py                              132         decision_service.cal
                                                                                           culate_decision_as_of_jalali
                                                                                           (
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                     84     migration_runner._apply_
                                                                                           canonical_jalali_excel_schem
                                                                                           a(db)
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    191     migration_runner._apply_
                                                                                           valid_jalali_and_derived_inp
                                                                                           ut_guards(db)
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    211 def test_canonical_financial
                                                                                           _period_jalali_guards_run_th
                                                                                           rough_both_migration_lineage
                                                                                           s(
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    255     # Jalali leap-year
                                                                                           Esfand 30 is valid.
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    367 def test_jalali_date_api_rem
                                                                                           ains_the_shared_validation_c
                                                                                           ontract():
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    368     from src.core.jalali
                                                                                           import validate_jalali_date
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    369     assert
                                                                                           validate_jalali_date((1403,
                                                                                           12, 29), label="date") ==
                                                                                           (1403, 12, 29)
D:\winprojects\analyzer\src\tests\test_task017_model_constraints.py                    371
                                                                                           validate_jalali_date((1402,
                                                                                           12, 30), label="date")
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                                1 """Explicit editor for a
                                                                                           company's canonical Jalali
                                                                                           fiscal calendar."""
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                               14     JALALI_MONTH_NAMES,
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                               58
                                                                                           values=JALALI_MONTH_NAMES,
                                                                                           width=45,
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                              127         self.month_var.set(J
                                                                                           ALALI_MONTH_NAMES[month -
                                                                                           1])
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                              129             f"تنظیم فعلی:
                                                                                           {JALALI_MONTH_NAMES[month -
                                                                                           1]}؛ تغییر فقط با انتخاب و
                                                                                           ذخیره صریح شما انجام
                                                                                           می‌شود."
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                              140         if month_name not
                                                                                           in JALALI_MONTH_NAMES:
D:\winprojects\analyzer\src\ui\company_fiscal_calendar.py                              146         month = JALALI_MONTH
                                                                                           _NAMES.index(month_name) + 1
D:\winprojects\analyzer\src\ui\company_registration.py                                  15     JALALI_MONTH_NAMES,
D:\winprojects\analyzer\src\ui\company_registration.py                                  76
                                                                                           values=JALALI_MONTH_NAMES,
                                                                                           width=39,
D:\winprojects\analyzer\src\ui\company_registration.py                                 161                 f"{row.initi
                                                                                           al_share_effective_jalali_da
                                                                                           te[0]:04d}/"
D:\winprojects\analyzer\src\ui\company_registration.py                                 162                 f"{row.initi
                                                                                           al_share_effective_jalali_da
                                                                                           te[1]:02d}/"
D:\winprojects\analyzer\src\ui\company_registration.py                                 163                 f"{row.initi
                                                                                           al_share_effective_jalali_da
                                                                                           te[2]:02d}"
D:\winprojects\analyzer\src\ui\company_registration.py                                 204             if month_name
                                                                                           not in JALALI_MONTH_NAMES:
D:\winprojects\analyzer\src\ui\company_registration.py                                 209             def
                                                                                           parse_jalali_date(raw: str,
                                                                                           code: str) -> tuple[int,
                                                                                           int, int]:
D:\winprojects\analyzer\src\ui\company_registration.py                                 215
                                                                                           share_effective_date =
                                                                                           parse_jalali_date(
D:\winprojects\analyzer\src\ui\company_registration.py                                 218
                                                                                           software_start_date =
                                                                                           parse_jalali_date(
D:\winprojects\analyzer\src\ui\company_registration.py                                 232                     fiscal_y
                                                                                           ear_start_month=JALALI_MONTH
                                                                                           _NAMES.index(month_name) +
                                                                                           1,
D:\winprojects\analyzer\src\ui\company_registration.py                                 234                     initial_
                                                                                           share_effective_jalali_date=
                                                                                           share_effective_date,
D:\winprojects\analyzer\src\ui\company_registration.py                                 235                     software
                                                                                           _use_start_jalali_date=softw
                                                                                           are_start_date,
D:\winprojects\analyzer\src\ui\report_import.py                                         27 from src.core.jalali import
                                                                                           validate_jalali_date
D:\winprojects\analyzer\src\ui\report_import.py                                         34 from src.ingestion.excel.can
                                                                                           onical_input import
                                                                                           DurationBasis,
                                                                                           JalaliPeriod, TemporalType
D:\winprojects\analyzer\src\ui\report_import.py                                         68 def _jalali_input(value:
                                                                                           str, label: str) ->
                                                                                           tuple[int, int, int]:
D:\winprojects\analyzer\src\ui\report_import.py                                         71         return
                                                                                           validate_jalali_date(parts,
                                                                                           label=label)
D:\winprojects\analyzer\src\ui\report_import.py                                         73         raise ReportDraftVal
                                                                                           idationError("JALALI_DATE_IN
                                                                                           VALID") from exc
D:\winprojects\analyzer\src\ui\report_import.py                                         79 ) -> tuple[RevisionContext,
                                                                                           ReportWriteMetadata,
                                                                                           JalaliPeriod]:
D:\winprojects\analyzer\src\ui\report_import.py                                        119     start = _jalali_input(_r
                                                                                           equired_text(values,
                                                                                           "period_start"),
                                                                                           "period_start")
D:\winprojects\analyzer\src\ui\report_import.py                                        120     end = _jalali_input(_req
                                                                                           uired_text(values,
                                                                                           "period_end"), "period_end")
D:\winprojects\analyzer\src\ui\report_import.py                                        148     period =
                                                                                           JalaliPeriod(temporal,
                                                                                           start, end, basis)
D:\winprojects\analyzer\src\ui\report_import.py                                        642         period:
                                                                                           JalaliPeriod, match:
                                                                                           object, company_name: str,
D:\winprojects\analyzer\src\ui\share_history.py                                         35 def _parse_jalali(value:
                                                                                           str) -> tuple[int, int,
                                                                                           int]:
D:\winprojects\analyzer\src\ui\share_history.py                                         42     from src.core.jalali
                                                                                           import validate_jalali_date
D:\winprojects\analyzer\src\ui\share_history.py                                         44         return
                                                                                           validate_jalali_date(parts,
                                                                                           label="jalali_date")
D:\winprojects\analyzer\src\ui\share_history.py                                        149                 ).order_by(C
                                                                                           anonicalShareObservation.eff
                                                                                           ective_jalali_year,
D:\winprojects\analyzer\src\ui\share_history.py                                        150                            C
                                                                                           anonicalShareObservation.eff
                                                                                           ective_jalali_month,
D:\winprojects\analyzer\src\ui\share_history.py                                        151                            C
                                                                                           anonicalShareObservation.eff
                                                                                           ective_jalali_day,
D:\winprojects\analyzer\src\ui\share_history.py                                        162                 lifecycle.so
                                                                                           ftware_use_start_jalali_year
                                                                                           ,
D:\winprojects\analyzer\src\ui\share_history.py                                        163                 lifecycle.so
                                                                                           ftware_use_start_jalali_mont
                                                                                           h,
D:\winprojects\analyzer\src\ui\share_history.py                                        164                 lifecycle.so
                                                                                           ftware_use_start_jalali_day,
D:\winprojects\analyzer\src\ui\share_history.py                                        172             effective =
                                                                                           (row.effective_jalali_year,
                                                                                           row.effective_jalali_month,
D:\winprojects\analyzer\src\ui\share_history.py                                        173
                                                                                           row.effective_jalali_day)
D:\winprojects\analyzer\src\ui\share_history.py                                        190             start = _parse_j
                                                                                           alali(self.start_var.get())
D:\winprojects\analyzer\src\ui\share_history.py                                        193
                                                                                           session,
                                                                                           company_id=company_id,
                                                                                           start_jalali_date=start,
D:\winprojects\analyzer\src\ui\share_history.py                                        213             effective = _par
                                                                                           se_jalali(self.effective_var
                                                                                           .get())
D:\winprojects\analyzer\src\ui\share_history.py                                        220                     effectiv
                                                                                           e_jalali_date=effective,
D:\winprojects\analyzer\src\valuation\service.py                                         9 from src.ingestion.market.qu
                                                                                           eries import JalaliDate,
                                                                                           select_market_price_as_of
D:\winprojects\analyzer\src\valuation\service.py                                        18 def calculate_valuation_as_o
                                                                                           f_jalali(
D:\winprojects\analyzer\src\valuation\service.py                                        23     as_of_jalali_date:
                                                                                           JalaliDate,
D:\winprojects\analyzer\src\valuation\service.py                                        28     Jalali source dates are
                                                                                           retained as provenance
                                                                                           metadata. They are never
D:\winprojects\analyzer\src\valuation\service.py                                        45     observation = select_mar
                                                                                           ket_price_as_of(session,
                                                                                           company_id,
                                                                                           as_of_jalali_date)
D:\winprojects\analyzer\src\valuation\service.py                                        49             f"Jalali date
                                                                                           {as_of_jalali_date!r}"
D:\winprojects\analyzer\src\valuation\service.py                                        62         "calendar":
                                                                                           "JALALI",
D:\winprojects\analyzer\src\valuation\service.py                                        63
                                                                                           "as_of_jalali_date":
                                                                                           as_of_jalali_date,
D:\winprojects\analyzer\src\valuation\service.py                                        64
                                                                                           "source_jalali_date": observ
                                                                                           ation.source_jalali_date,
D:\winprojects\analyzer\src\valuation\service.py                                        71     if observation.source_ja
                                                                                           lali_date !=
                                                                                           as_of_jalali_date:
D:\winprojects\analyzer\src\valuation\service.py                                        72         selected_date =
                                                                                           "-".join(f"{part:02d}" for
                                                                                           part in observation.source_j
                                                                                           alali_date)
D:\winprojects\analyzer\src\valuation\service.py                                        73         analysis_date =
                                                                                           "-".join(f"{part:02d}" for
                                                                                           part in as_of_jalali_date)
D:\winprojects\analyzer\src\valuation\__init__.py                                       23 from src.valuation.service
                                                                                           import MarketPriceUnavailabl
                                                                                           eError, calculate_valuation_
                                                                                           as_of_jalali
D:\winprojects\analyzer\src\valuation\__init__.py                                       44     "calculate_valuation_as_
                                                                                           of_jalali",


PS D:\winprojects\analyzer>
(analyzer) Stop-Transcript
**********************
Windows PowerShell transcript end
End time: 20261221152333
**********************
