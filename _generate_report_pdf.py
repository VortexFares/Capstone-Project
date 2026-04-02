"""
Generate a professional PDF report for the Capstone Project.
Compact 3-6 page version with embedded charts and diagrams.
"""
import os
from fpdf import FPDF
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ============================================================
# Generate pipeline flow diagram
# ============================================================
def create_pipeline_diagram():
    """Create a visual pipeline flow diagram."""
    fig, ax = plt.subplots(figsize=(10, 3.2))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 3)
    ax.axis('off')

    phases = [
        ("Phase 1\nData Cleaning", "#4472C4"),
        ("Phase 2\nFeature Engineering", "#ED7D31"),
        ("Phase 3A\nEDA & Visualization", "#70AD47"),
        ("Phase 3B\nMath Basics", "#7030A0"),
    ]

    box_w, box_h = 2.0, 1.6
    y_center = 1.5
    start_x = 0.3
    gap = 0.35

    for i, (label, color) in enumerate(phases):
        x = start_x + i * (box_w + gap)
        rect = mpatches.FancyBboxPatch(
            (x, y_center - box_h / 2), box_w, box_h,
            boxstyle="round,pad=0.15",
            facecolor=color, edgecolor='#333333', linewidth=1.5, alpha=0.9
        )
        ax.add_patch(rect)
        ax.text(x + box_w / 2, y_center, label,
                ha='center', va='center', fontsize=10, fontweight='bold',
                color='white', linespacing=1.4)

        if i < len(phases) - 1:
            arrow_x = x + box_w + 0.03
            ax.annotate('', xy=(arrow_x + gap - 0.06, y_center),
                        xytext=(arrow_x, y_center),
                        arrowprops=dict(arrowstyle='->', color='#333333', lw=2.5))

    fig.suptitle("Data Analysis Pipeline Overview", fontsize=13, fontweight='bold', y=0.97)
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    plt.savefig("cleaned/pipeline_diagram.png", dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print("  Created: pipeline_diagram.png")


def create_missing_values_chart():
    """Create a horizontal bar chart of top missing value columns."""
    columns = [
        'Pool QC', 'Misc Feature', 'Alley', 'Fence', 'Mas Vnr Type',
        'Fireplace Qu', 'Lot Frontage', 'Garage Qual', 'Garage Yr Blt',
        'Garage Cond', 'Garage Finish', 'Garage Type', 'Bsmt Exposure',
        'BsmtFin Type 2', 'Bsmt Qual'
    ]
    counts = [2917, 2824, 2732, 2358, 1775, 1422, 490, 159, 159, 159, 159, 157, 83, 81, 80]
    pcts = [c / 2930 * 100 for c in counts]

    fig, ax = plt.subplots(figsize=(10, 5))
    colors = ['#C0392B' if p > 50 else '#E67E22' if p > 10 else '#27AE60' for p in pcts]
    bars = ax.barh(columns[::-1], pcts[::-1], color=colors[::-1], edgecolor='#333', linewidth=0.5)

    for bar, pct in zip(bars, pcts[::-1]):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height() / 2,
                f"{pct:.1f}%", va='center', fontsize=8.5, color='#333')

    ax.set_xlabel("Percentage Missing (%)", fontsize=11)
    ax.set_title("Top 15 Columns with Missing Values (Before Cleaning)", fontsize=13, fontweight='bold')
    ax.set_xlim(0, 105)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig("cleaned/missing_values_chart.png", dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print("  Created: missing_values_chart.png")


def create_cleaning_flowchart():
    """Create a flowchart showing the cleaning process steps."""
    fig, ax = plt.subplots(figsize=(8, 6))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    ax.axis('off')

    steps = [
        ("Load Raw CSV\n(2930 rows x 82 cols)", "#4472C4", 7.2),
        ("Fix Data Types\n(MS SubClass, Yr Sold)", "#5B9BD5", 6.0),
        ("Impute Missing Values\n(27 columns, domain logic)", "#ED7D31", 4.8),
        ("Remove Duplicates\n(0 found)", "#A5A5A5", 3.6),
        ("Cap Outliers at 99th %ile\n(SalePrice)", "#C0392B", 2.4),
        ("Drop ID Columns\n(Order, PID)", "#7030A0", 1.2),
        ("Output: Cleaned CSV\n(2930 rows x 80 cols)", "#70AD47", 0.0),
    ]

    box_w, box_h = 5.0, 0.85
    x_center = 4.0

    for i, (label, color, y) in enumerate(steps):
        x = x_center - box_w / 2
        rect = mpatches.FancyBboxPatch(
            (x, y), box_w, box_h,
            boxstyle="round,pad=0.12",
            facecolor=color, edgecolor='#333', linewidth=1.2, alpha=0.88
        )
        ax.add_patch(rect)
        ax.text(x_center, y + box_h / 2, label,
                ha='center', va='center', fontsize=9.5, fontweight='bold',
                color='white', linespacing=1.3)

        if i < len(steps) - 1:
            next_y = steps[i + 1][2]
            ax.annotate('', xy=(x_center, next_y + box_h),
                        xytext=(x_center, y),
                        arrowprops=dict(arrowstyle='->', color='#333', lw=2))

    fig.suptitle("Phase 1: Data Cleaning Pipeline", fontsize=14, fontweight='bold', y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("cleaned/cleaning_flowchart.png", dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print("  Created: cleaning_flowchart.png")


def create_feature_summary_chart():
    """Create a visual summary of features engineered."""
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.axis('off')

    categories = [
        ("Encoding", ["Neighborhood (one-hot, 27 cols)", "Bldg Type (one-hot, 4 cols)",
                       "Kitchen Qual (ordinal, 1-5)"], "#4472C4"),
        ("Scaling", ["Gr Liv Area (StandardScaler)", "Lot Area (StandardScaler)"], "#ED7D31"),
        ("New Features", ["Price Per SqFt (domain)", "Total SF (domain)",
                          "Qual Area (interaction)", "SalePrice Log (transform)",
                          "Year Built Era (binning)"], "#70AD47"),
        ("Reduction", ["Dropped r > 0.95 pairs"], "#C0392B"),
    ]

    x_positions = [0.06, 0.28, 0.52, 0.82]
    for (cat_name, items, color), x in zip(categories, x_positions):
        ax.text(x, 0.92, cat_name, transform=ax.transAxes,
                fontsize=12, fontweight='bold', color=color, va='top')
        for j, item in enumerate(items):
            ax.text(x + 0.01, 0.82 - j * 0.12, f"- {item}", transform=ax.transAxes,
                    fontsize=8.5, color='#333', va='top')

    fig.suptitle("Phase 2: Feature Engineering Summary", fontsize=14, fontweight='bold', y=0.99)
    plt.tight_layout(rect=[0, 0, 1, 0.93])
    plt.savefig("cleaned/feature_summary.png", dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print("  Created: feature_summary.png")


# ============================================================
# PDF Builder
# ============================================================
class ReportPDF(FPDF):

    def header(self):
        if self.page_no() > 1:
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(120, 120, 120)
            self.cell(0, 8, 'Capstone Project Report  |  Ames Housing Data Analysis Pipeline', 0, 0, 'L')
            self.cell(0, 8, f'Page {self.page_no()}', 0, 1, 'R')
            self.set_draw_color(200, 200, 200)
            self.line(10, 13, 200, 13)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 7)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

    def chapter_title(self, title, color=(35, 55, 90)):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(*color)
        self.cell(0, 10, title, 0, 1, 'L')
        self.set_draw_color(*color)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(3)

    def section_title(self, title, color=(50, 80, 130)):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(*color)
        self.cell(0, 7, title, 0, 1, 'L')
        self.ln(1)

    def body_text(self, text):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(40, 40, 40)
        self.multi_cell(0, 4.5, text)
        self.ln(1.5)

    def bullet_point(self, text, indent=12):
        self.set_font('Helvetica', '', 9)
        self.set_text_color(40, 40, 40)
        x = self.get_x()
        self.set_x(x + indent)
        self.cell(4, 4.5, "-", 0, 0)
        self.multi_cell(0, 4.5, f"  {text}")
        self.ln(0.5)

    def add_table(self, headers, rows, col_widths=None):
        if col_widths is None:
            col_widths = [190 / len(headers)] * len(headers)
        # Header
        self.set_font('Helvetica', 'B', 8)
        self.set_fill_color(35, 55, 90)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 6, h, 1, 0, 'C', True)
        self.ln()
        # Rows
        self.set_font('Helvetica', '', 7.5)
        self.set_text_color(40, 40, 40)
        fill = False
        for row in rows:
            if fill:
                self.set_fill_color(240, 245, 250)
            else:
                self.set_fill_color(255, 255, 255)
            max_h = 6
            for i, cell_txt in enumerate(row):
                lines = self.multi_cell(col_widths[i], 4.5, cell_txt, split_only=True)
                needed = len(lines) * 4.5 + 1.5
                if needed > max_h:
                    max_h = needed
            x_start = self.get_x()
            y_start = self.get_y()
            for i, cell_txt in enumerate(row):
                self.set_xy(x_start + sum(col_widths[:i]), y_start)
                self.rect(x_start + sum(col_widths[:i]), y_start, col_widths[i], max_h, 'DF' if fill else 'D')
                self.set_xy(x_start + sum(col_widths[:i]) + 1, y_start + 0.5)
                self.multi_cell(col_widths[i] - 2, 4.5, cell_txt)
            self.set_xy(x_start, y_start + max_h)
            fill = not fill
        self.ln(2)

    def add_image_centered(self, path, w=170, caption=None):
        if not os.path.exists(path):
            self.body_text(f"[Image not found: {path}]")
            return
        x = (210 - w) / 2
        if self.get_y() + 60 > 275:
            self.add_page()
        self.image(path, x=x, w=w)
        if caption:
            self.set_font('Helvetica', 'I', 7)
            self.set_text_color(100, 100, 100)
            self.cell(0, 5, caption, 0, 1, 'C')
            self.ln(1)


def build_pdf():
    pdf = ReportPDF()
    pdf.alias_nb_pages()
    pdf.set_auto_page_break(auto=True, margin=18)

    # ========================================
    # PAGE 1: Cover + Introduction + Pipeline Overview
    # ========================================
    pdf.add_page()
    pdf.ln(10)
    pdf.set_font('Helvetica', 'B', 26)
    pdf.set_text_color(35, 55, 90)
    pdf.cell(0, 12, 'Data Analysis Pipeline', 0, 1, 'C')
    pdf.set_font('Helvetica', '', 16)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 10, 'Capstone Project Report', 0, 1, 'C')
    pdf.ln(3)
    pdf.set_draw_color(35, 55, 90)
    pdf.set_line_width(0.7)
    pdf.line(65, pdf.get_y(), 145, pdf.get_y())
    pdf.ln(4)
    pdf.set_font('Helvetica', '', 11)
    pdf.set_text_color(60, 60, 60)
    pdf.cell(0, 7, 'Dataset: Ames Housing  |  2,930 Residential Sales  |  Ames, Iowa  |  2006-2010', 0, 1, 'C')
    pdf.cell(0, 7, 'Author: Fares  |  Date: April 2026', 0, 1, 'C')
    pdf.ln(4)

    # Pipeline diagram
    if os.path.exists("cleaned/pipeline_diagram.png"):
        pdf.add_image_centered("cleaned/pipeline_diagram.png", w=160,
                               caption="Figure 1: Pipeline Architecture")

    pdf.ln(1)
    pdf.chapter_title("1. Introduction")
    pdf.body_text(
        "This report documents a complete data analysis pipeline built on the Ames Housing "
        "dataset (Dean De Cock, Journal of Statistics Education). The dataset contains 2,930 "
        "observations with 82 variables describing residential properties. The pipeline is "
        "structured into three phases: Data Cleaning, Feature Engineering, and Exploratory "
        "Data Analysis with Mathematical Foundations."
    )
    pdf.body_text(
        "Key research questions: (1) Which features most strongly predict sale price? "
        "(2) How do quality, size, and construction era interact to influence price? "
        "(3) Can we quantify the premium buyers pay for high-quality construction? "
        "(4) How mathematically similar are the feature profiles of extreme-price homes?"
    )

    # ========================================
    # PAGE 2: Phase 1 (Cleaning) + Phase 2 (Feature Engineering)
    # ========================================
    pdf.add_page()
    pdf.chapter_title("2. Phase 1: Data Cleaning", color=(68, 114, 196))

    pdf.body_text(
        "The raw dataset (2,930 rows x 82 columns) was cleaned through a systematic pipeline: "
        "data type corrections, missing value imputation, duplicate detection, outlier treatment, "
        "and identifier column removal. All steps are encapsulated in a reusable clean_data() function."
    )

    # Compact issues table
    pdf.add_table(
        ["Issue", "Details", "Resolution"],
        [
            ["Wrong types", "MS SubClass, Yr Sold stored as int", "Converted to string"],
            ["Missing values", "27 columns; Pool QC 99.6%, Alley 93.2%", "Domain-driven imputation"],
            ["Duplicates", "0 found", "No action needed"],
            ["Outliers", "SalePrice up to $755K", "Capped at 99th percentile"],
            ["ID columns", "Order, PID are identifiers", "Dropped both"],
        ],
        col_widths=[30, 80, 80]
    )

    pdf.section_title("Missing Value Strategy")
    pdf.body_text(
        "Most missing values carry meaning (e.g., missing Pool QC = no pool). Strategy: "
        "\"None\" for absent categorical features (pool, garage, basement, fence); 0 for "
        "absent numeric features (garage area, basement SF); neighborhood median for Lot "
        "Frontage; mode for Electrical (1 missing value). Validation confirmed: no nulls in "
        "key columns, all SalePrice > 0, correct column count (80). Output: "
        "cleaned/AmesHousing_cleaned.csv (2,930 x 80)."
    )

    # Missing values chart (compact)
    if os.path.exists("cleaned/missing_values_chart.png"):
        pdf.add_image_centered("cleaned/missing_values_chart.png", w=125,
                               caption="Figure 2: Missing Value Distribution")

    pdf.ln(1)
    pdf.chapter_title("3. Phase 2: Feature Engineering", color=(237, 125, 49))

    pdf.body_text(
        "Feature engineering transformed cleaned data into analysis-ready representations "
        "through encoding, scaling, domain features, and redundancy removal."
    )

    pdf.add_table(
        ["Feature", "Type", "Rationale"],
        [
            ["Neighborhood (27 dummies)", "One-Hot", "Location is a primary price driver"],
            ["Bldg Type (4 dummies)", "One-Hot", "Building type affects price independently"],
            ["Kitchen Qual (1-5)", "Ordinal", "Natural ordering Poor to Excellent"],
            ["Gr Liv Area / Lot Area Scaled", "Scaling", "StandardScaler for ML compatibility"],
            ["Price Per SqFt", "Domain", "Isolates quality/location from size"],
            ["Total SF (Bsmt + Above)", "Domain", "Total livable space metric"],
            ["Qual Area (Qual x Area)", "Interaction", "Captures non-linear quality-size premium"],
            ["SalePrice Log", "Transform", "Reduces skewness from ~1.2 to ~0.1"],
            ["Year Built Era", "Binning", "Groups years into meaningful construction eras"],
        ],
        col_widths=[55, 25, 110]
    )

    pdf.body_text(
        "Redundancy removal: feature pairs with |r| > 0.95 were identified and the weaker "
        "predictor of SalePrice was dropped. Output: cleaned/AmesHousing_features.csv."
    )

    # ========================================
    # PAGE 3-4: Phase 3A (EDA) + Phase 3B (Math)
    # ========================================
    pdf.add_page()
    pdf.chapter_title("4. Phase 3A: Exploratory Data Analysis", color=(112, 173, 71))

    pdf.body_text(
        "EDA systematically examined the engineered dataset through distribution analysis, "
        "categorical comparisons, correlation analysis, and multi-dimensional visualization."
    )

    # Distributions
    if os.path.exists("cleaned/distributions.png"):
        pdf.add_image_centered("cleaned/distributions.png", w=150,
                               caption="Figure 3: Distribution of SalePrice, Living Area, and Overall Quality")

    pdf.body_text(
        "SalePrice is right-skewed (median ~$160K, tail to $755K). Living area centers around "
        "800-1,800 sqft. Overall Quality is symmetric, centered at 5-6."
    )

    # Heatmap
    if os.path.exists("cleaned/heatmap.png"):
        pdf.add_image_centered("cleaned/heatmap.png", w=120,
                               caption="Figure 4: Correlation Heatmap -- Top 10 Predictors of SalePrice")

    pdf.body_text(
        "Overall Qual (r ~ 0.80) and engineered features (Qual Area, Total SF) dominate the "
        "top correlations. Quality 10 homes average 4-5x the price of Quality 3-4 homes. "
        "Year Built Era shows a U-shaped pattern: pre-1940 homes hold value well versus "
        "mid-century (1940-1979), while 2000+ homes command the highest prices. Size and "
        "quality interact multiplicatively -- at any given size, higher-quality homes sell "
        "for substantially more."
    )

    # Scatter
    if os.path.exists("cleaned/scatter.png"):
        pdf.add_image_centered("cleaned/scatter.png", w=120,
                               caption="Figure 5: SalePrice vs Living Area (color=Quality, size=Basement)")

    # ========================================
    # Math Basics (compact)
    # ========================================
    pdf.chapter_title("5. Phase 3B: Mathematical Foundations", color=(112, 48, 160))

    pdf.body_text(
        "Core mathematical operations were implemented from first principles using NumPy: "
        "(1) Manual mean/std of SalePrice matched built-in functions to full precision. "
        "(2) Broadcasting-based z-score standardization matched StandardScaler output "
        "(small ~1e-3 difference due to population vs. sample std). "
        "(3) Cosine similarity between highest and lowest-priced homes showed moderate "
        "similarity, indicating they differ in feature proportions, not just magnitude. "
        "(4) Conditional probability: ~90%+ of high-quality homes (Qual >= 7) sell above "
        "the median price, confirming quality as a reliable price indicator."
    )

    # ========================================
    # PAGE 5-6: Key Findings + Next Steps + Appendix
    # ========================================
    pdf.add_page()
    pdf.chapter_title("6. Key Findings and Conclusions")

    pdf.section_title("Finding 1: Quality is the Dominant Price Predictor")
    pdf.body_text(
        "Overall Quality (r ~ 0.80) is the single strongest predictor. Each unit increase "
        "on the 1-10 scale adds $20K-$40K to average price, with the effect accelerating "
        "at higher levels. Homes rated 7+ have >90% probability of selling above median."
    )

    pdf.section_title("Finding 2: Size and Quality Interact Multiplicatively")
    pdf.body_text(
        "A large high-quality home is worth far more than the sum of separate size and quality "
        "premiums. The Qual Area interaction feature captured this non-linear relationship and "
        "achieved one of the highest correlations with SalePrice."
    )

    pdf.section_title("Finding 3: Construction Era Shows a U-Shaped Pattern")
    pdf.body_text(
        "Newest homes (2000+) command the highest prices, but pre-1940 homes hold value "
        "well compared to mid-century construction. This reflects competing premiums for "
        "modern amenities versus historic character and established neighborhoods."
    )

    pdf.ln(2)
    pdf.chapter_title("7. Next Steps")
    pdf.bullet_point(
        "Predictive Modeling: Train regression models (Linear Regression, Random Forest, "
        "XGBoost) and benchmark with cross-validated RMSE and R-squared."
    )
    pdf.bullet_point(
        "Feature Selection: Apply Lasso regularization or recursive feature elimination "
        "to identify the optimal feature subset."
    )
    pdf.bullet_point(
        "Neighborhood Deep-Dive: Analyze price trends at the neighborhood level to "
        "identify micro-market dynamics."
    )
    pdf.bullet_point(
        "Financial Crisis Impact: Quantify how the 2008 crisis affected Ames housing "
        "prices across the 2006-2010 period."
    )

    pdf.ln(2)
    pdf.chapter_title("Appendix: Project Structure")
    pdf.add_table(
        ["File", "Description", "Phase"],
        [
            ["raw/AmesHousing.csv", "Original dataset (2,930 x 82)", "Input"],
            ["01_cleaning.ipynb", "Data loading, cleaning, validation", "Phase 1"],
            ["02_features.ipynb", "Feature engineering and transformation", "Phase 2"],
            ["03_eda.ipynb", "Exploratory data analysis", "Phase 3A"],
            ["04_math.ipynb", "Mathematical computations", "Phase 3B"],
            ["report.md / report.pdf", "Written report (this document)", "Report"],
        ],
        col_widths=[55, 85, 50]
    )

    # ========================================
    # Save
    # ========================================
    output_path = "report.pdf"
    pdf.output(output_path)
    print(f"\nPDF saved to: {output_path}")
    print(f"Total pages: {pdf.page_no()}")


# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    print("Generating diagrams...")
    create_pipeline_diagram()
    create_missing_values_chart()
    create_cleaning_flowchart()
    create_feature_summary_chart()
    print("\nBuilding PDF report...")
    build_pdf()
    print("Done.")
