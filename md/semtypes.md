# Seminole Data Types

## Introduction



Seminole defines a small number of custom data types for internal
purposes. Most of these are used in public interfaces, and thus
implementors should be aware of them. This chapter documents such
types.



All definitions are portable (i.e. identical across target
abstraction layer implementations) unless otherwise noted.

## Types

### <type>HttpdUint16</type>



```
typedef unsigned short HttpdUint16;
```



This type is normally defined by the portability layer. It should
be a 16-bit unsigned integer on the target platform. Shown above
is a typical definition for most architectures.

### <type>HttpdUint32</type>



```
typedef unsigned long HttpdUint32;
```



This type is normally defined by the portability layer. It should
be a 32-bit unsigned integer on the target platform. Shown above
is a typical definition for most architectures.

### <structname>HttpdPair</structname>



```
struct HttpdPair
{
  const char   *mpKey;
  const char   *mpValue;
}
```



This struct is used to store name/value pairs, such as
HTTP or MIME headers. provides a method to search a sorted series of
HttpdPairs.

### <type>HttpdIpAddress</type>



```
typedef unsigned long HttpdIpAddress;
```



Provides a binary representation of an Internet Protocol
address.




This type definition may vary from one target platform to
another. The POSIX abstraction layer
definition is shown here.



To reference the local IP stack, the constant
HTTPD\_LOCALHOST can be used. This constant
evaluates to a value of HttpdIpAddress which may be
used to initialize or compare (for equality only) another variable
of type HttpdIpAddress.

### <type>HttpdIpPort</type>



```
typedef unsigned short HttpdIpPort;
```



Provides a binary representation of a TCP/IP
port number.




This type definition may vary from one target platform to
another. The POSIX abstraction layer
definition is shown here.

### <type>HttpdProtocolVersion</type>



```
typedef unsigned short HttpdProtocolVersion;
```



Used to encode HTTP version specifications, for
purposes of comparison and matching appropriate responses to
requests made via a particular version. Predefined constants
exist for the HTTP versions in use at the time
of this writing, as described in .
Version comparisons can be made through use of the standard
numerical comparison operators. can
be used to generate a HttpdProtocolVersion
representation of an ASCII version string.

**Predefined <type>HttpdProtocolVersion</type> Constants**

| Constant Name | HTTP Version |
| --- | --- |
| HTTPv09 | HTTP/0.9 |
| HTTPv10 | HTTP/1.0 |
| HTTPv11 | HTTP/1.1 |