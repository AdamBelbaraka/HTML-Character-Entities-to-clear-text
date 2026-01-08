# HTML Character Entities to Clear Text Converter

Description
-----------
A simple Python script that converts HTML character entities into readable text.

Features
--------
- **HTML Conversion:** Converts named entities (e.g. `&amp;`) and numeric entities
  (decimal `&#65;` and hex `&#x41;`).
- **User Input:** Interactive command-line interface for easy use.
- **Simple Implementation:** Clean, minimal code that's easy to understand and modify.

How It Works
------------
The script takes a string containing HTML character entities and converts them
to the corresponding characters using Python's `html.unescape()` function.

Usage
-----
Run the script:

```bash
python main.py
```

When prompted, enter text containing HTML entities:

```
HTML text : Adam &amp; Co &#33;
```

The script will output the converted text:

```
Clear text : Adam & Co !
```

Code Overview
-------------
- `html_entities_to_text(html_text)`: Accepts a string with HTML entities and returns the converted text.

Requirements
------------
- Python 3.x

Example
-------
Input:

```
HTML text : Hello &amp; welcome to &lt;site&gt;!
```

Output:

```
Clear text : Hello & welcome to <site>!
```

License
-------
Feel free to use, modify, and share.
