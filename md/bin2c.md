# Using the bin2c Tool

## Introduction



The `bin2c` tool is a simple utility that can be used to
take binary files and encode them as C arrays. This is mainly useful for
encoding content packaged with toolSCPG, which produces
a single binary file as output.



This is often the most efficient (and easiest) way to get content included
into an embedded system. The included data can be encapsulated as a
HttpdMemoryDataSource and passed to an instance of
fsRomFileSystem.

## Usage



When Seminole is built, `bin2c` is placed in
`built/tools`.



The following command-line options are accepted by `bin2c`:

**bin2c Command Line Options**

|  |  |
| --- | --- |
| `-o` | Set the output filename. This option is required. A usage message is generated if it is not set. |
| `-h` | If this option is specified, a header file is generated. The filename of the header file must follow this option. |

Anything else is taken to be the file name of a file to turn into an
initialized array and the corresponding symbol name to call that array
(see below).
More than one file may be generated in a single output file.



Typically, `bin2c` is used to encapsulate a
`content.pkg` file:



`bin2c -o content.c -h content.h website=content.pkg`



The above would generate a header and source file that define an array
called `website`. The header file would look similar to the
following:



`unsigned const char website[16384];`



Because the size of the array is included even in the header file, the size
of the file can be easily determined with a construct such as:

```
HttpdMemoryDataSource website_data(website, sizeof(website));
```