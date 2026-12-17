# Using the SCPG Tool

## Introduction



SCPG runs on the development host and compacts
content from the filesystem to form a single binary image that can be
served from the embedded host's ROM filesystem. The
term ROM filesystem is really a misnomer, because the
content package can actually be stored anywhere as long as it can be
accessed as a . Optionally,
SCPG can even compress certain components of the
content so that it takes less space. The data source is then interpreted
by a object.



SCPG is written in Perl but calls
upon other tools for certain things (such as compression). In addition
to the main tool, other tools such as are provided that can be useful for dealing with the content package
after it's assembled.

## Usage



When Seminole is built, SCPG is placed in
`built/tools`.
It can be run from that directory and can (usually) locate all of
its required files from the path that it is executed in.



During the build process of the example binary a small content package
(called `semweb.pkg`) is built from the content in
the `src/example/html` directory.
The example `content.cfg` provides examples of most
options.



The following command-line options are accepted by SCPG:

**SCPG Command Line Options**

|  |  |
| --- | --- |
| `-h` | Show help and usage information for command line arguments. |
| `-v` | Verbose. Give a summary of the content as it is processed. |
| `-o` | Set the output filename. If this option is not specified, it defaults to `content.pkg`. |



If a filename is specified (without any option) it is taken to be
the input configuration file. If an input configuration filename is
not specified, SCPG defaults to `content.cfg` in
the current working directory.

## Input Configuration File Format



The format of the configuration file is similar to most
UNIX command line shells.
Tokens of one or more non-whitespace characters are separated by one
or more whitespace characters. Both single and double quotes may be
used to specify tokens containing whitespace. The beginning and
ending quoting characters must match. If single quotes are used,
then double quotes are ignored inside quoted strings. If double
quotes are used, then single quotes can be used inside a
double quoted string.



Comments are allowed. They are begun by the `#`
character and extend to the end of that line. Comments can begin at
any point in a line and terminate with the end of the line.



Within quoted strings, the backslash character can be used to escape to
certain special values. The following escape sequences are recognized:

**SCPG Escape Sequences**

|  |  |
| --- | --- |
| `\xXX` | This interprets the two characters following the `x` as a hexadecimal representation of the ASCII character. |
| `\{V}` | This extracts the environment variable named `V`. For example: `path \{HOME}/public\_html` |
| `\p` | This is the current process identifier of the SCPG process. Commonly used with the `vmfile` directive to specify a temporary working file. |
| `\s` | A space. |
| `\n` | An ASCII newline. |
| `\r` | An ASCII carriage return. |
| `\t` | An ASCII tab. |
| `\q` | A single-quote character. |
| `\d` | A double-quote character. |
| `\\` | A literal `\` character. |



In addition, lines in `content.cfg` which are in
the form of `name = value` will set the environment
variable called name to the value
value (taking into account any escape characters).
Double quotes are not recognized as special characters in the above
form. For example, this:

```
my_var = "This is in environ[]"
```

Would actually set the variable my\_var to the
string containing the double quotes and spaces. Even though quoting is
not relevant for setting environment variables, the escape sequences
defined above work on the left hand side and can be used to put
special characters into environment variables.



Lines in the configuration file that are neither blank nor comments
are interpreted as directives by SCPG.



The following directives are available:

**SCPG Configuration File Directives**

|  |  |
| --- | --- |
| `use` | Set or clears options and flags. One or more options may be listed on the command line following this directive. If the option is preceeded by a - then the option is disabled, otherwise it is enabled. Available options are listed in . |
| `mime` | Add an entry to the extension-to-MIME type mapping table. As SCPG processes the directory hierarchy it will try to guess the MIME type of any files that aren't explicitly given MIME types. The guess is done based upon the extension of the file. Each `mime` statement adds one or more extensions to a MIME type. For example, `mime text/html html htm hypertxt` would mean that files ending in `.html`, `.htm`, and `.hypertxt` are assumed to be have the MIME type `text/html`. More than one `mime` statement can be issued for each MIME type; each additional mapping is added to the list (the example statement could easily be written as three statements, one for each extension). |
| `mime\_map` | Specify an Apache-style `mime.types` file. This is an alternative to specifying the MIME mappings manually using the `mime` directive described above. If you have a `mime.types` file in the standard Apache format, then this directive causes it to be sucked in and thus populate the MIME mapping table. For example, `mime\_map /var/www/conf/mime.types` would read in the common MIME mappings from a standard Apache installation on an OpenBSD system. |
| `filter` | Specify a series of filters to apply to a specific MIME type. The first argument is the MIME type to trigger on. The second argument is the MIME type to actually encode the file as (this is what the HTTP client gets). Optionally, the output MIME type may be a `-` which means the input MIME type is the same as the output MIME type. The remaining arguments are all filter specifiers that are executed from left to right. See . |
| `encoding` | Specify the recommended encoding for a specific MIME type. The format of the ROM filesystem allows for different files to be encoded using different means. For example, some files may use a compressed encoding or perhaps a tokenized form. As with MIME types, SCPG tries to guess the correct encoding based upon a file's MIME type (of course, this can be overridden on a file-by-file basis). Its syntax is otherwise similar to the `mime` directive. |
| `path` | Specify the directories containing the root files for the package. Using the example of an average Apache installation (crunching a document root into a ROM filesystem): `path /var/www/htdocs`. More than one directory may be specified in this statement. In that case the content package contains the union of all the files in all the root paths. |
| `listing` | Specify the filename of the listing files. Each directory that is to contain actual files (not intermediate directories) must have an associated listing file. The listing file explicitly determines which files in a directory go into the ROM image (to avoid working files being mistakenly added). Listing files also allow MIME and encoding parameters to be overridden on a file-by-file basis. By default, listing files are called `content.lst` (one per directory). However, some people may wish to name them something else, such as `.content.lst` so that they are hidden files. This directive permits such a change. |
| `vmpath` | Specify the temporary working file name prefix. See for more information. |
| `define` | This statement is used to define new constructs (such as encodings) to SCPG. The first argument to `define` is the type of the object to define. Subsequent arguments are depend on the type of construct. Further discussion of encoding types (for when the second argument is encoding) is found in the next section. Alignment is covered in its own section as well. |
| `script` | This statement is used to load Perl code into a special namespace (`ExternalScript`) within SCPG; somewhat of a plug-in. This is most useful for Perl-based filters. See . |



**SCPG Configuration File Options**

|  |  |
| --- | --- |
| `subdirs` | Setting this option will include additional information in the ROM image so that directory listings can be constructed. By default, `subdirs` is disabled to save image space. |
| `bad-filter-error` | Normally if a filter does not complete successfully construction of the content package is aborted and an error is returned. If this option is set and a filter fails, it is just skipped and processing continues normally. |

## Virtual Memory Files



SCPG needs several temporary files when building
the content package. Tempoary files are used to represent the partially
constructed content package as well as for the various stages of
content preprocessing.



The names of these temporary files begin with a prefix that is
specified with the `vmpath` command. This setting
should point to an appropriate place for storing temporary files.
As a convention it should end in a period and SCPG
will append unique strings to this path when constructing temporary files.



This parameter typically defaults to something sane. On UNIX systems
it defaults to `/tmp/vmXXXX.`. On Windows
it defaults to `c:\temp\vmXXXX.`. Where
`XXXX` is replaced with the process id of
SCPG. If the environment variable
`TEMP` is set then that overrides the default
directory (but not the filename). Optionally this prefix can
point to a RAM disk to increase performance if one of sufficient
capacity is available.

## Filters



SCPG allows preprocessing to be done on content
before it is packaged. For each possible MIME type
one or more filters may be run on the input. The output of each filter
is passed as the input to the next in succession. After all filters
have been applied to a file the MIME may optionally
be changed and the file is passed to the appropriate encoder.



Filters are specified with the `filter` keyword and
attached to a specific MIME type. The following
are the built-in filters:

**SCPG Filter Types**

|  |  |
| --- | --- |
| `html-squish` | This filter should only be applied to HTML (or similar files). It removes redundant whitespace when possible to shorten the final content length. This reduces storage requirements and transmission time of the file. For a further reduction in storage the file can also be encoded with a compressor. This encoding can optionally take an argument of `keep-comments` to prevent removal of HTML comments. |
| `external` | This represents a filter operation that is performed by an external program. The supplied argument is the operating system command to run. If the argument to this filter contains the string `\_\_input\_\_` and `\_\_output\_\_` then those strings are substituted with the input and output file names of the filter, respectively. Otherwise the external filter is given its input on standard in and the output is read from standard out. |
| `perl` | This filter relies on the fact that SCPG is written in Perl. Using code loaded with the `script` keyword, subroutines in that code can be called. If the subroutine returns true the filter operation is considered successful, otherwise failure is assumed. |



The `external` filter can be quite useful for quick
transformations using UNIX
tools such as `tr`. For example, to remove all of
the `$` from a document, use the following filter rule:
`filter text/html - "external:tr -d '$'"`



The `perl` filter is quite powerful because all of the
constructs of Perl are available for processing
content. The syntax of the `perl` filter argument is
similar to that of normal Perl subroutine calls:
`perl:mysub(1,2,foo)`
The above filter argument would result in a call
to an included subroutine called `mysub` with four arguments.
The first argument is always passed in by SCPG
and is a reference to a hash that contains the following members:

**SCPG Perl Filter Hashref Contents**

|  |  |
| --- | --- |
| `input\_file` | This is the name of the input file, which is also opened for reading with a handle of `INPUT`. |
| `output\_file` | This is the name of the output file, whic is also opened for writing with a handle of `OUTPUT`. |

## Encoding Types



As briefly described in the previous section, the
`define` directive can be used to add new
encoding types. This section describes the particulars of how
SCPG implements encoding.



By default, there is encoding type predefined by
SCPG: `stored`.
This is the most basic encoding method. The content is stored
in the ROM image as is. This is
the most efficient encoding in terms of speed but the least efficient
in terms of space. In fact, on some operating systems that map the
ROM package into the address space a direct send
to the TCP/IP stack can be performed without any
copying overhead.



However, other encodings can be established by use of the
`define` directive. Seminole supports a simple
compression scheme based upon the LZRW1/KH algorithm that has been
floating around the net for some time. Seminole also
supports a more efficient (but slower) compression engine based on
LZ with arithmatic coding. The compressors are bundled as helper
applications compiled during the normal Seminole build.
A description of how to add the compressors as encoding types will
be illustrated below.



The initial part of an encoding type definition in the input
configuration file is `define encoding`. After
`encoding`, the next argument is the symbolic name by
which the encoding is known to SCPG with the ID
number used by Seminole to decode the data in parentheses.



Following the symbolic name and ID is the encoding access method.
Currently, all encodings are accessed as external helper
applications signified by the argument `helper`, but
this argument gives room for future expansion.



The arguments following the access method are the command and arguments
to execute. Certain tokens are replaced during execution of the helper:

**SCPG Encoder Symbols**

|  |  |
| --- | --- |
| `\_\_is\_ascii\_\_` | Set to either the string ascii or binary depending on whether the input file's MIME type requires any format conversion. |
| `\_\_source\_file\_\_` | This is expanded to the name of the input file that is to be used as the source of data. |
| `\_\_output\_file\_\_` | This is the name of the file that the encoded data should be written to. This file should be opened in binary append mode as there may be existing data that can not be clobbered in the file. |



For example, to attach the supplied compression helper app to
encodings called `lzrw1kh` and `lzari`,
you can add the following directives to your input configuration file:
`define encoding lzrw1kh(1) helper lzrw1kh_compress 16384  \
                                               __source_file__ \
	                                       __output_file__

     define encoding lzari(2)   helper lzari_compress   16384  \
                                               __source_file__ \
                                               __output_file__`



The number in parenthesis after the encoding name is the codepoint
that is used to reference the encoding in the runtime portion of
Seminole. It is important that the numbers always are associated
with the correct encoding. It is correct to define two
`lzari` encodings with different block sizes as long
as the code point is always 2.



The first parameter to compressor (`lzrw1kh\_compress`
or `lzari\_compress`), `16384`, is the
block size that the tool tries to compress with. There is a fixed
amount of overhead per compressed block, however; the larger this value,
the more memory is required by Seminole during decompression of the
file.



The compression helpers also need to
know the native size of an unsigned short (as represented by
HTTPD\_USHRT\_SZ in `seminole.h`)
as found on the hardware running Seminole. This is done by setting an
environment variable named HTTPD\_USHRT\_SZ to the
value that Seminole on the target will be using. For example:
`HTTPD_USHRT_SZ = 2`
The special value of host will also work in this
context to signify that the value used should be that of the host
currently running SCPG (for non-cross-compiled
configurations).

## Alignment



For efficiency reasons, it is often desirable to align content on specific
addresses. This can be especially true of certain kinds of flash memory.
Alignments can be specified either globally or on a per-mime-type basis.



To define an alignment specific to HTML pages of 16 bytes, for example,
add the following to the configuration file:
`define alignment text/html   16`



To define an alignment for all content that does not have a specific
alignment of 8 bytes, the following may be added to the configuration
file:
`define alignment * 8`




An alignment of 0 means no alignment. This can be used to override a
default alignment to not align various infrequently used MIME types.




Currently, no attempt is made to optimize content by placing files with
larger alignments first. It is expected that some common sense is used
when assigning alignments.

## Listing File Format



After setting up an appropriate input configuration file, the only
remaining step is to create listing files in each of the subdirectories
beneath the directory named by the `path` directive.



The format of a listing file is straightforward. In the simplest case,
it is line-by-line listing of filenames. For example:
`order.html
    pizza.html
    sandwich.html
    frootloops.html`
The same escape sequences defined in are allowed in filenames placed in the
listing file.



However, an optional override block may follow the filename. For
example, let's assume that a directory contains a
`tar.gz` file. In that case, you would
like to override the default MIME type (unless you
can give SCPG a hint to guess the correct type based
on the extension).



To do this, the listing file might appear as follows:
`index.html
    file.tar.gz     [x-application/octet-stream]`



In addition, assuming we wanted to use a different encoding type
(`lzrw1kh`, for example) we could specify both
overrides as follows:
`index.html
     download.html     [x-application/octet-stream:lzrw1kh]`



Or, optionally, we could specify the compressed encoding for
`index.html` and leave
`download.html`'s encoding alone:
`index.html        [:lzrw1kh]
     download.html     [x-application/octet-stream]`



It can become tedious to place every file in the listing file.
SCPG allows filename globbing with a slightly
different syntax than usual:
`GLOB *.html [:html-squish]`
In this case, SCPG would suck up all of the files
that match the pattern `\*.html` and apply the
`html-squish` encoding to them. Of course, the
default MIME type may be overridden. In which case,
it applies to all of the files:
`GLOB *.html [text/super-html:html-squish]`
`GLOB` lines and regular filenames can be intermixed.
As with regular filenames, the pattern can contain escaped characters.