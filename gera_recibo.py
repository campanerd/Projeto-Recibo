from fpdf import FPDF

# 1 - Variáveis
cliente = input("Informe o nome do cliente\n")
consulta = input("Informe o tipo de consulta\n")
vlr = input("Informe o valor da consulta\n")

# 2 - Layout do Recibo
pdf = FPDF()
pdf.add_page()
pdf.set_font('Arial', "", 20)
pdf.image("dados/rec.jpg", x=0, y=0)
pdf.text(80, 86, cliente)
pdf.output("recibo.pdf")
print("Recibo gerado com sucesso!")