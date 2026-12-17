# <classname>HttpdTimeStamp</classname> Reference

## Introduction



The profusion of alternative time and date format conventions makes
it advantageous to provide a single point of conversion and
storage. HttpdTimeStamp provides such an
interface. Methods are provided to populate its member variables
from ANSI C time\_t values and
various character string formats, as well as to compare a
previously constructed HttpdTimeStamp with a
current one.

## Public Methods

### <function>Parse</function>



bool
HttpdTimeStamp::Parse
const char \*p\_str\_rep



Given formatted string p\_str\_rep, populate the parent object's
member variables with time and date information. The input
character string may be formatted in a few alternative ways, as
described by the following table:

**Supported Time Format Specifications**

| Format Type | Example |
| --- | --- |
| RFC 822 | Sun, 06 Nov 1994 08:49:37 GMT |
| RFC 850 | Sunday, 06-Nov-94 08:49:37 GMT |
| ANSI C asctime() | Sun Nov 6 08:49:37 1994 |

Returns true upon success,
false upon failure.

### <function>Convert</function>



bool
HttpdTimeStamp::Convert
const struct tm \*p\_tm



Given a pointer to an ANSI C time structure
p\_tm, populate the member
variables of the current HttpdTimeStamp object.



Returns true upon success,
false upon failure.

### <function>Compare</function>



int
HttpdTimeStamp::Compare
const HttpdTimeStamp \*p\_to



Compares the parent HttpdTimeStamp object
with the one indicated by p\_to, and indicates their relationship
along a timeline.



Returns -1 if p\_to is in the future relative to the
called HttpdTimeStamp,
0 if they are equal, or
1 if p\_to is in the past.

## Public Data

### <varname>mDay</varname>



`unsigned int` mDay



The numerical day-of-month (e.g. `16`).

### <varname>mMonth</varname>



`unsigned int` mMonth



An internal table index resulting in an English representation of
the month.

### <varname>mYear</varname>



`unsigned int` mYear



The numerical year (e.g. `1996`).

### <varname>mHour</varname>



`unsigned int` mHour



The numerical hour (e.g. `07`).

### <varname>mMinute</varname>



`unsigned int` mMinute



The numerical minute (e.g. `54`).

### <varname>mSecond</varname>



`unsigned int` mSecond



The numerical second (e.g. `33`).