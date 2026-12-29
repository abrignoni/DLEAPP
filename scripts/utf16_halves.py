"""Make text built from UTF-16 escapes storable."""

import re

_PAIR = re.compile('[\ud800-\udbff][\udc00-\udfff]')


def join_halves(text):
    """Text with the two UTF-16 halves of one character joined, and a half on its own as '\\ud83d'.

    An escape such as '\\ud83d' stands for one UTF-16 unit, so an emoji is written as two. Neither
    the database nor the reports can hold a half.
    """
    text = _PAIR.sub(lambda pair: pair.group().encode('utf-16-le', 'surrogatepass').decode('utf-16-le'), text)
    return text.encode('utf-8', 'backslashreplace').decode('utf-8')
