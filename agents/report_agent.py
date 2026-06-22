from fpdf import FPDF

def generate_report(
        summary,
        entities,
        qa,
        output_path):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.multi_cell(0,10,"SUMMARY")

    pdf.multi_cell(0,10,summary)

    pdf.multi_cell(0,10,"ENTITIES")

    pdf.multi_cell(0,10,str(entities))

    pdf.multi_cell(0,10,"Q&A")

    pdf.multi_cell(0,10,qa)

    pdf.output(output_path)