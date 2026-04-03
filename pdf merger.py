from pypdf import PdfWriter

merger = PdfWriter()

pdfs = []
n = int(input(" how many pdfs you want to merge :"))

for i in range (0 ,n ):
   name = input(f" enter the name of the pdf {i+1} :") 
   pdfs.append((name))

for pdf in pdfs:
    merger.append(pdf)

merger.write("out-basic.pdf")