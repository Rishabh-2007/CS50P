from PIL import Image,ImageOps
import sys

if len(sys.argv) < 3:
    sys.exit("Too few command line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command line arguments")

infile = sys.argv[1]
outfile = sys.argv[2]

inName, inExtension = infile.split(".")
outName, outExtension = outfile.split(".")
extensionfile = ["jpg", "jpeg", "png"]

if not inExtension.lower() and outExtension.lower() in extensionfile:
    sys.exit("Invalid Ouput")

try:
    muppetPhoto = Image.open(infile)
    shirtpic = Image.open("shirt.png")
except FileNotFoundError:
    sys.exit("Input does not exist")

if inExtension != outExtension:
    sys.exit("Input and Output have different extensions")

shirtSize = shirtpic.size

muppet = ImageOps.fit(muppetPhoto, shirtSize)
muppet.paste(shirtpic, shirtpic)
muppet.save(outfile)
