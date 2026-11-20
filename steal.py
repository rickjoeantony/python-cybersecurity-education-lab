from pptx import Presentation
from pptx.util import Pt

def create_presentation():
    # Initialize Presentation
    prs = Presentation()

    # Helper function to add a slide with title and content
    def add_slide(title_text, content_text_list):
        slide_layout = prs.slide_layouts[1]  # Content layout (Title + Bullet points)
        slide = prs.slides.add_slide(slide_layout)
        
        # Set Title
        title = slide.shapes.title
        title.text = title_text
        
        # Set Content
        body_shape = slide.shapes.placeholders[1]
        tf = body_shape.text_frame
        tf.clear()  # Clear default text

        for point in content_text_list:
            p = tf.add_paragraph()
            p.text = point
            p.level = 0
            p.font.size = Pt(18)  # Set font size for readability

    # --- SLIDE 1: Title Slide ---
    slide_layout = prs.slide_layouts[0]  # Title Slide layout
    slide = prs.slides.add_slide(slide_layout)
    title = slide.shapes.title
    subtitle = slide.shapes.placeholders[1]
    
    title.text = "Handwriting-to-Text Conversion using Python"
    subtitle.text = "[Student Name]\nRoll Number: [Roll Number]\nDepartment of Computer Science and Engineering\n[Institution Name]"

    # --- SLIDE 2: Introduction ---
    add_slide("Introduction", [
        [cite_start]"Project Overview: A system to recognize handwritten characters from images and convert them into machine-readable text using Python. [cite: 7]",
        [cite_start]"Background: Integrates image processing (OpenCV) and deep learning techniques (TensorFlow/PyTorch). [cite: 8]",
        [cite_start]"Objective: Demonstrates the practical application of OCR in digitizing handwritten input for document automation. [cite: 9]"
    ])

    # --- SLIDE 3: Problem Identification ---
    add_slide("Problem Identification", [
        [cite_start]"Existing Issues: Traditional OCR tools (like Tesseract) fail with irregular or cursive handwriting. [cite: 11]",
        [cite_start]"Limitation: Rule-based algorithms cannot adapt to wide variations in human handwriting. [cite: 12]",
        [cite_start]"Challenges: Handwriting varies in slant, size, spacing, and style. [cite: 13]",
        [cite_start]"Dependency: Current systems require high-quality input images and extensive preprocessing. [cite: 14]"
    ])

    # --- SLIDE 4: Methodology ---
    add_slide("Methodology", [
        [cite_start]"Approach: The pipeline includes preprocessing, character segmentation, feature extraction, and classification. [cite: 16]",
        [cite_start]"Tools & Technologies: Python, OpenCV, and deep learning frameworks (TensorFlow/PyTorch). [cite: 17]",
        [cite_start]"Core Algorithm: Utilizes Convolutional Neural Networks (CNNs) for high recognition accuracy. [cite: 18]"
    ])

    # --- SLIDE 5: Implementation (System Architecture) ---
    add_slide("Implementation (System Architecture)", [
        [cite_start]"1. Input Image: Raw handwritten image. [cite: 20]",
        "2. [cite_start]Image Preprocessing: Grayscale conversion, noise removal, binarization, and resizing. [cite: 21]",
        "3. [cite_start]Character Segmentation: Separating lines, words, and individual characters. [cite: 22]",
        "4. [cite_start]Feature Extraction & Recognition: Using CNN or SVM to recognize readable text. [cite: 23]",
        "5. [cite_start]Output Text: Final digital text generation. [cite: 24]"
    ])

    # --- SLIDE 6: Results ---
    add_slide("Results", [
        [cite_start]"Output: Accurately converts handwritten text into digital format automatically. [cite: 26]",
        [cite_start]"Performance: Provides high accuracy using machine learning/deep learning models. [cite: 27]",
        [cite_start]"Efficiency: Saves time and effort compared to manual typing. [cite: 28]",
        [cite_start]"Versatility: Can process scanned documents or photos of handwritten notes. [cite: 29]"
    ])

    # --- SLIDE 7: Conclusion ---
    add_slide("Conclusion", [
        [cite_start]"Summary: This project contributes to advancements in document automation and accessibility by digitizing handwritten input. [cite: 31]",
        [cite_start]"Future Enhancements: Future work may focus on improving generalization for regional handwriting styles, which pretrained models sometimes struggle with. [cite: 32]"
    ])

    # --- SLIDE 8: References ---
    add_slide("References", [
        [cite_start]"S. Mori, H. Nishida, and H. Yamada, Optical Character Recognition, Wiley, 1999. [cite: 34]",
        "G. [cite_start]Bradski and A. Kaehler, Learning OpenCV, O'Reilly Media, 2008. [cite: 35]",
        "Y. [cite_start]LeCun et al., 'Gradient-based learning applied to document recognition,' IEEE Proceedings, 1998. [cite: 36]",
        "M. [cite_start]Abadi et al., 'TensorFlow: Large-Scale Machine Learning,' 2016. [cite: 37]"
    ])

    # Save the presentation
    prs.save('Handwriting_To_Text_Final.pptx')
    print("Presentation saved as 'Handwriting_To_Text_Final.pptx'")

if __name__ == "__main__":
    create_presentation()