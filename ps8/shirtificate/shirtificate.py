from fpdf import FPDF


class PDF(FPDF):
    def header(self):
        self.set_font("helvetica", style="B", size=40)
        self.cell(0, 50, "CS50 Shirtificate", align="C")
        self.image("shirtificate.png", x=10, y=70, w=190)


def main():
    name = input("Name: ")
    pdf = PDF()
    pdf.add_page(orientation="portrait", format="A4")
    pdf.set_font("helvetica", size=24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(140)
    pdf.cell(0, 10, f"{name} took CS50", align="C")
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
