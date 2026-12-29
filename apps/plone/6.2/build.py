"""Build step: small changes to the installed packages, and compiled translations."""
import pathlib
import sys

site = pathlib.Path(sys.argv[1])

# Text of PDF files for the search: the original starts pdftotext through a shell, which this image does not have.
f = site / 'Products/PortalTransforms/libtransforms/commandtransform.py'
text = f.read_text()
old = '        command = f"{self.binary} {self.binaryArgs}"\n        process = subprocess.run(\n            command, shell=True, input=data, stdout=subprocess.PIPE\n        )\n'
assert text.count(old) == 1, 'commandtransform.py changed: look at this patch again'
f.write_text(text.replace(old, '        process = subprocess.run(\n            [self.binary, *self.binaryArgs.split()], input=data, stdout=subprocess.PIPE\n        )\n'))

from pythongettext.msgfmt import Msgfmt, PoSyntaxError   # noqa: E402

done = bad = 0
for po in site.glob('**/*.po'):
    try:
        po.with_suffix('.mo').write_bytes(Msgfmt(str(po), name=po.stem).getAsFile().read())
        done += 1
    except (PoSyntaxError, UnicodeDecodeError) as error:
        bad += 1
        print('translation left out:', po.relative_to(site), type(error).__name__)
print(done, 'translations compiled,', bad, 'left out')
assert done > 400
