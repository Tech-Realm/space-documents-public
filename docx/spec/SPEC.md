# docx

## Goal

An editable .docx for people who need Word, generated without python-docx, valid enough for Word, Pages and LibreOffice.

## Steps

1. Write the content as markdown.
2. `python3 code/md2docx.py in.md out.docx --title 'Title'`.
3. `python3 code/check_docx.py out.docx 'Expected heading'` validates parts and XML.
4. On macOS, `textutil -convert txt out.docx` reads it back as a second opinion.
5. Brand styling: open in Word, apply the client's template (styles keep built-in names Heading1-3, Title, Quote).

## Edge cases

- Images are not embedded by this converter; add them in Word or ship a PDF instead.
- Nested lists flatten to one level.

## Don'ts

- Don't email .docx with tracked changes from internal reviews; accept/reject first.
- Don't put keys or passwords in documents.
