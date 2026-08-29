"""
Build final paper: use template cover + add content from page 2
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, Emu, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import copy

doc = Document("d:/1yanjiusheng/作业/工程数值/template_clean.docx")

# ===== Access main body =====
body = doc.element.body
nsmap = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}

# ===== Add section break (new page) =====
# Create a section break paragraph (page break)
def add_page_break_section(doc):
    """Add a section break (new page) after existing content."""
    body = doc.element.body

    # Create a new paragraph with section break
    # We need: <w:p><w:pPr><w:sectPr><w:type w:val="nextPage"/></w:sectPr></w:pPr></w:p>
    p_xml = (
        '<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:pPr>'
        '<w:sectPr>'
        '<w:type w:val="nextPage"/>'
        '</w:sectPr>'
        '</w:pPr>'
        '</w:p>'
    )
    p_elem = parse_xml(p_xml)
    body.append(p_elem)
    return p_elem

add_page_break_section(doc)

# ===== Helper functions =====
def add_paragraph_styled(text, font_name="Times New Roman", font_size=11,
                         bold=False, italic=False, alignment=None,
                         first_line_indent=None, space_before=0, space_after=0,
                         line_spacing=1.25):
    """Add a paragraph with specified formatting."""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(font_size)
    run.bold = bold
    run.italic = italic
    # Set East Asian font
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
        rPr.append(rFonts)
    else:
        rFonts.set(qn("w:eastAsia"), "SimSun")

    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing

    if alignment is not None:
        p.alignment = alignment
    if first_line_indent is not None:
        pf.first_line_indent = first_line_indent

    return p

def add_heading_styled(text, level=1):
    """Add a heading."""
    font_size = 14 if level == 1 else 12
    space_before = 18 if level == 1 else 12
    space_after = 6 if level == 1 else 4
    p = add_paragraph_styled(
        text, font_size=font_size, bold=True,
        space_before=space_before, space_after=space_after,
        line_spacing=1.25
    )
    return p

def add_body(text):
    """Add body paragraph with first-line indent ~10mm."""
    return add_paragraph_styled(
        text, font_size=11,
        first_line_indent=Cm(1),
        line_spacing=1.25
    )

def add_body_no_indent(text, font_size=11):
    """Add body paragraph without indent."""
    return add_paragraph_styled(
        text, font_size=font_size,
        line_spacing=1.25
    )

def add_empty():
    """Add empty paragraph for spacing."""
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    return p

# ====== PAPER CONTENT ======

# Title
add_empty()
p = add_paragraph_styled(
    "Review of Fracture and Damage Analysis of Concrete Using Discrete Element Method",
    font_size=14, bold=True, alignment=WD_ALIGN_PARAGRAPH.CENTER,
    space_after=6, line_spacing=1.25
)

add_empty()

# Author
add_paragraph_styled(
    "ZHAO Yeqi",
    font_size=11, alignment=WD_ALIGN_PARAGRAPH.CENTER,
    line_spacing=1.25
)
add_paragraph_styled(
    "(College of Architecture and Transportation Engineering, Guilin University of Technology)",
    font_size=11, alignment=WD_ALIGN_PARAGRAPH.CENTER,
    line_spacing=1.25
)

add_empty()

# Abstract
p = doc.add_paragraph()
run1 = p.add_run("Abstract: ")
run1.bold = True
run1.font.name = "Times New Roman"
run1.font.size = Pt(11)
rPr1 = run1._r.get_or_add_rPr()
rFonts1 = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
rPr1.append(rFonts1)

run2 = p.add_run(
    "This paper presents a comprehensive review of the application of the Discrete Element Method (DEM) "
    "for fracture and damage analysis of concrete at the mesoscale. The paper begins with the fundamental "
    "principles of DEM, including the mesoscale representation of concrete as a heterogeneous four-phase "
    "material comprising aggregates, mortar matrix, interfacial transition zones (ITZs), and pores. Various "
    "contact models employed for fracture simulation, such as the parallel-bond model, flat-joint model, "
    "and softening contact models, are discussed in detail. A systematic review of DEM applications in "
    "concrete fracture under tensile, compressive, and dynamic loading conditions is presented, with emphasis "
    "on crack initiation mechanisms, propagation patterns, and failure characteristics. Recent advances in "
    "hybrid approaches, including coupled DEM-FEM and DEM-CFD methods, as well as micro-CT-based mesoscale "
    "modeling, are examined. Key challenges including computational cost, parameter calibration difficulties, "
    "and Poisson's ratio limitations are addressed, along with promising future research directions."
)
run2.font.name = "Times New Roman"
run2.font.size = Pt(11)
rPr2 = run2._r.get_or_add_rPr()
rFonts2 = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
rPr2.append(rFonts2)

p.paragraph_format.line_spacing = 1.25

add_empty()

# Keywords
p = doc.add_paragraph()
run1 = p.add_run("KEYWORDS: ")
run1.bold = True
run1.font.name = "Times New Roman"
run1.font.size = Pt(11)
rPr1 = run1._r.get_or_add_rPr()
rFonts1 = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
rPr1.append(rFonts1)

run2 = p.add_run(
    "Discrete Element Method; Concrete Fracture; Mesoscale Modeling; Crack Propagation; "
    "Damage Analysis; Interfacial Transition Zone"
)
run2.font.name = "Times New Roman"
run2.font.size = Pt(11)
rPr2 = run2._r.get_or_add_rPr()
rFonts2 = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
rPr2.append(rFonts2)

p.paragraph_format.line_spacing = 1.25

add_empty()

# ===== SECTION 1: INTRODUCTION =====
add_heading_styled("1  Introduction")
add_body(
    "Concrete is the most widely used construction material in civil engineering infrastructure worldwide. "
    "As a quasi-brittle material, concrete exhibits complex fracture behavior that arises from its heterogeneous "
    "internal structure at the mesoscale. Understanding the fracture and damage mechanisms of concrete is "
    "essential for predicting the performance and safety of concrete structures under various loading conditions. "
    "Over the past decades, significant efforts have been devoted to developing numerical methods capable of "
    "capturing the complex fracture processes in concrete."
)
add_body(
    "Among various numerical approaches, the Discrete Element Method (DEM), originally proposed by Cundall and "
    "Strack (1979) for granular materials, has emerged as a powerful tool for modeling concrete fracture. Unlike "
    "continuum-based methods such as the Finite Element Method (FEM), DEM treats the material as an assembly of "
    "distinct particles or blocks that interact through contact laws, making it particularly well-suited for "
    "simulating discontinuous processes such as crack initiation, propagation, coalescence, and fragmentation. "
    "The inherent ability of DEM to handle large displacements and separations between particles allows it to "
    "naturally capture the transition from continuum to discontinuum behavior during fracture."
)
add_body(
    "The application of DEM to concrete fracture analysis has grown substantially in recent years, driven by "
    "increasing computational power and advances in contact models. Researchers have developed sophisticated "
    "mesoscale concrete models that explicitly represent the composite nature of concrete, including aggregates, "
    "mortar matrix, interfacial transition zones (ITZs), and voids. These models have been successfully employed "
    "to simulate fracture behavior under various loading conditions, including tension, compression, shear, and "
    "dynamic loading."
)
add_body(
    "This paper provides a comprehensive review of the state of the art in DEM-based fracture and damage analysis "
    "of concrete. The remainder of this paper is organized as follows. Section 2 describes the fundamental "
    "principles of DEM for concrete fracture modeling, including the basic methodology, mesoscale representation "
    "of concrete, and contact models. Section 3 reviews applications of DEM in concrete fracture under different "
    "loading conditions. Section 4 discusses recent advances in hybrid and multi-physics approaches. Section 5 "
    "addresses current challenges and future research directions, followed by conclusions in Section 6."
)

# ===== SECTION 2: FUNDAMENTALS =====
add_heading_styled("2  Fundamentals of DEM for Concrete Fracture Modeling")
add_heading_styled("2.1  Basic Principles of the Discrete Element Method", level=2)
add_body(
    "The Discrete Element Method models a material as an assembly of distinct particles (typically disks in 2D "
    "or spheres in 3D) that interact through contact forces. The motion of each particle is governed by Newton's "
    "second law, and the force-displacement law governs the contact behavior between particles. The explicit "
    "time-stepping scheme, typically using the central difference method, is employed to integrate the equations "
    "of motion."
)
add_body(
    "At each time step, the calculation cycle involves two alternating phases: (1) the application of the "
    "force-displacement law to update contact forces based on relative displacements at contacts, and (2) the "
    "application of Newton's second law to update particle positions and velocities based on the resultant forces "
    "and moments. For concrete fracture modeling, bonded contact models are employed to represent the cohesive "
    "behavior of the cementitious matrix. When the stress at a contact exceeds the bond strength, the bond breaks, "
    "representing the formation of a microcrack. The accumulation of these bond breakages constitutes the fracture "
    "process, enabling DEM to capture the entire failure sequence from distributed damage to localized cracking "
    "and ultimately to complete fragmentation."
)

add_heading_styled("2.2  Mesoscale Representation of Concrete", level=2)
add_body(
    "Concrete is a highly heterogeneous material at the mesoscale (typically defined as the scale of millimeters "
    "to centimeters). A realistic mesoscale model of concrete must capture its key constituents: aggregates, "
    "mortar matrix, ITZs around aggregates, and pores. The ITZ, which forms due to the wall effect of cement "
    "particles near aggregate surfaces, is widely recognized as the weakest phase in concrete and plays a crucial "
    "role in fracture initiation."
)
add_body(
    "Two main approaches are employed for generating mesoscale concrete models in DEM. The first approach directly "
    "uses spherical or circular particles to represent aggregates, with the remaining space filled by smaller "
    "particles representing mortar. The second approach generates aggregates with realistic shapes derived from "
    "actual aggregate gradation curves and then fills the simulation domain with DEM particles, assigning different "
    "properties to particles belonging to different phases. Aggregate volume fractions typically range from 30% "
    "to 50% in concrete. Studies by Zhu et al. (2025) demonstrated that increasing the aggregate content from "
    "30% to 40% reduced the tensile strength by approximately 26%, while further increase from 40% to 45% led "
    "to a partial recovery due to enhanced aggregate interlocking."
)

add_heading_styled("2.3  Contact Models for Fracture Simulation", level=2)
add_body(
    "The choice of contact model is critical for accurate fracture simulation. The most widely used contact "
    "models for concrete fracture include the Parallel-Bond Model (PBM), which is the standard bonded-particle "
    "model where contacts are represented as cement-like bonds with finite stiffness and strength. The PBM can "
    "transmit both forces and moments between particles, and bond failure occurs when the applied stress exceeds "
    "the bond strength in either tension or shear. The Flat-Joint Model (FJM) addresses a key limitation of the "
    "PBM by providing a finite-sized interface rather than a point contact. The FJM divides the contact interface "
    "into multiple sectors, each of which can fail independently, allowing better representation of residual "
    "strength after bond failure. Li et al. (2024) developed a 3D flat-joint model with softening effect (FJMS) "
    "and demonstrated its capability to capture fracture modes I, II, and III in concrete. Softening contact "
    "models incorporate strain-softening behavior after the peak strength is reached, providing a more realistic "
    "representation of the fracture process zone. Linear, bilinear, and exponential softening laws have been "
    "investigated, with the linear softening mode found to be optimal for many applications."
)

# ===== SECTION 3: REVIEW OF APPLICATIONS =====
add_heading_styled("3  Review of DEM Applications in Concrete Fracture")

add_heading_styled("3.1  Fracture under Tensile Loading", level=2)
add_body(
    "Tensile fracture is a primary failure mode in concrete structures, as concrete is inherently weak in tension. "
    "DEM simulations of uniaxial tension tests have provided valuable insights into the tensile fracture mechanisms "
    "at the mesoscale. Under tensile loading, cracks typically initiate in the ITZ regions around aggregates, "
    "where the local stress concentration is highest due to the stiffness mismatch between aggregates and mortar."
)
add_body(
    "As loading progresses, ITZ microcracks propagate into the mortar matrix and coalesce to form macrocracks. "
    "The crack path is strongly influenced by aggregate distribution, with cracks tending to propagate around "
    "aggregates rather than through them in normal-strength concrete. The tortuous crack path contributes to "
    "the fracture energy dissipation through mechanisms including aggregate interlocking, frictional sliding "
    "along crack surfaces, and microcrack branching."
)
add_body(
    "Zhu et al. (2025) employed PFC2D to simulate mesoscale cracking processes in concrete under tensile stress, "
    "incorporating aggregates, mortar, ITZ, and pores. Their results revealed four distinct displacement patterns "
    "during the fracture process: tensile compliant (initial crack appearance), tensile opposite (crack opening), "
    "mixed tensile-shear (transition phase), and shear opposite (ultimate failure). Three-point bending tests of "
    "notched beams have also been extensively modeled, with DEM simulations successfully reproducing the load-CMOD "
    "curves and capturing the size effect phenomena."
)

add_heading_styled("3.2  Fracture under Compressive Loading", level=2)
add_body(
    "Compressive fracture of concrete exhibits more complex failure mechanisms compared to tensile fracture, "
    "involving multiple cracking modes and a larger fracture process zone. Under uniaxial compression, the failure "
    "process typically proceeds through several stages. Initially, distributed microcracks form at the ITZs with "
    "little effect on the overall stress-strain response. With increasing load, microcracks propagate into the "
    "mortar matrix and start to coalesce, marking the onset of stable crack growth. Near peak stress, crack growth "
    "accelerates and becomes unstable, leading to the formation of macroscopic splitting or shear bands."
)
add_body(
    "Gao et al. (2024) proposed a novel DEM approach that explicitly models the heterogeneous ITZ through "
    "multi-layer contacts. Their study identified four distinct displacement patterns under compression: tensile "
    "compliant mode signaling initial crack appearance, tensile opposite mode indicating crack opening, mixed "
    "tensile-shear mode during the transition phase, and shear opposite mode at ultimate failure. Cracks were "
    "found to initiate in ITZs, propagate through the mortar matrix, and form complex serpentine paths. The "
    "effect of aggregate properties on compressive fracture has shown that higher aggregate volume fractions "
    "generally lead to increased compressive strength, although this effect diminishes at very high aggregate "
    "contents due to ITZ percolation."
)

add_heading_styled("3.3  Fracture under Dynamic Loading", level=2)
add_body(
    "Understanding the dynamic fracture behavior of concrete is essential for structures subjected to impact, "
    "blast, and seismic loading. DEM has proven particularly effective for simulating dynamic fracture due to "
    "its ability to handle the high strain rates, large deformations, and extensive fragmentation associated "
    "with dynamic loading conditions."
)
add_body(
    "Concrete exhibits significant strain-rate sensitivity, with both compressive and tensile strength increasing "
    "with increasing strain rate. At low to moderate strain rates (10^-5 to 10^0 s^-1), the strength enhancement "
    "is primarily attributed to the time-dependent nature of crack growth. At high strain rates (10^1 to 10^3 s^-1), "
    "the inertial confinement effect becomes dominant, leading to a transition from a single dominant crack to "
    "multiple diffuse cracking patterns. A coupled DEM/CFD technique developed by researchers (2025) investigated "
    "the combined effects of strain rate, free water, and aggregate fragmentation, showing that free water "
    "confinement in pores retards fracture propagation and aggregate fragmentation becomes significant at strain "
    "rates above 100 s^-1."
)

# ===== SECTION 4: RECENT ADVANCES =====
add_heading_styled("4  Recent Advances in Hybrid and Multi-Physics Approaches")

add_heading_styled("4.1  Coupled DEM-FEM Methods", level=2)
add_body(
    "To leverage the strengths of both methods, coupled DEM-FEM approaches have been developed in which DEM is "
    "used in regions where large deformations and fracture occur, while FEM is used in regions that remain elastic "
    "or undergo small deformations. This coupling significantly reduces computational cost while maintaining "
    "accuracy in the fracture process zone. Three main coupling strategies have been employed: sequential coupling, "
    "overlapping coupling, and partitioned coupling."
)
add_body(
    "Chen et al. (2025) developed a novel 3D DEM mesoscale model of steel fiber reinforced concrete (SFRC) "
    "coupled with FDM for SHPB simulation. The model incorporated matrix, aggregate, ITZ, and steel fibers. "
    "Analysis of microcrack propagation, contact force fields, and energy absorption revealed that steel fibers "
    "increase the energy absorption capacity by approximately 40% under dynamic loading, demonstrating the "
    "potential of coupled approaches for studying fiber reinforcement mechanisms."
)

add_heading_styled("4.2  DEM-CFD Coupling", level=2)
add_body(
    "Coupled DEM-CFD (Computational Fluid Dynamics) approaches have emerged as a powerful tool for studying the "
    "hydro-mechanical behavior of concrete, including the effect of pore water on fracture behavior. In these "
    "approaches, DEM handles the solid phase while CFD handles the fluid phase in pores and cracks. The fluid "
    "flow in pores and cracks creates pore pressure that alters the effective stress state, affecting crack "
    "initiation and propagation. Under dynamic loading, the presence of free water in pores creates a confining "
    "effect that retards crack propagation, leading to increased apparent strength."
)

add_heading_styled("4.3  Micro-CT-Based Mesoscale Modeling", level=2)
add_body(
    "Advances in X-ray micro-computed tomography (micro-CT) have enabled the creation of realistic DEM models "
    "based on actual concrete microstructures. Micro-CT scanning provides high-resolution 3D images of concrete "
    "internal structure, including aggregate shapes, pore distribution, and crack patterns. These images can be "
    "directly converted into DEM models, eliminating the need for idealized aggregate generation algorithms. "
    "Both 2D and 3D models have been developed, with comparisons showing that 3D DEM provides more accurate "
    "predictions of fracture behavior, particularly for tortuous crack paths and complex fracture patterns."
)

# ===== SECTION 5: CHALLENGES =====
add_heading_styled("5  Challenges and Future Directions")
add_body(
    "Despite the significant progress in DEM-based fracture analysis of concrete, several challenges remain. "
    "Computational cost is a primary concern, as DEM simulations at the mesoscale require a large number of "
    "particles to adequately represent the heterogeneous structure of concrete. A typical 3D mesoscale concrete "
    "specimen may contain millions of particles, requiring extensive computational resources. GPU-accelerated "
    "computing and adaptive domain decomposition strategies offer promising avenues for addressing this challenge."
)
add_body(
    "Parameter calibration remains a critical challenge, as the accuracy of DEM simulations depends on the "
    "selection of micro-parameters such as contact stiffness, bond strength, and friction coefficients. These "
    "parameters are not directly measurable from experiments and must be calibrated through iterative processes. "
    "The development of standardized calibration procedures and the integration of machine learning techniques "
    "for parameter identification represent important research directions."
)
add_body(
    "Standard DEM formulations with spherical particles have an inherent limitation on the achievable Poisson's "
    "ratio, typically restricted to values below 0.25 for 2D and 0.33 for 3D configurations. While advanced "
    "contact models such as the flat-joint model can partially overcome this limitation, it remains a concern "
    "for materials with higher Poisson's ratios. Future research directions include the integration of multi-scale "
    "modeling frameworks, the development of more efficient GPU-based parallel computing algorithms, the "
    "incorporation of chemo-mechanical coupling for studying durability phenomena, and the application of machine "
    "learning for parameter identification and surrogate modeling."
)

# ===== SECTION 6: CONCLUSIONS =====
add_heading_styled("6  Conclusions")
add_body(
    "This paper has presented a comprehensive review of the application of the Discrete Element Method for "
    "fracture and damage analysis of concrete. The key findings can be summarized as follows:"
)
add_body(
    "(1) DEM has proven to be a powerful and versatile tool for simulating concrete fracture at the mesoscale. "
    "Its inherent ability to handle discontinuities makes it particularly suitable for modeling crack initiation, "
    "propagation, and fragmentation processes that are challenging for continuum-based methods."
)
add_body(
    "(2) The mesoscale representation of concrete as a heterogeneous four-phase material (aggregates, mortar, ITZ, "
    "and pores) is essential for accurate fracture simulation. The ITZ plays a critical role as the weakest link, "
    "where most cracks initiate under both tensile and compressive loading."
)
add_body(
    "(3) Advanced contact models, including the parallel-bond model, flat-joint model, and softening contact "
    "models, enable DEM to capture the complex fracture behavior of concrete, including size effects, "
    "strain-rate sensitivity, and mixed-mode fracture."
)
add_body(
    "(4) Recent advances in hybrid approaches (DEM-FEM, DEM-CFD) and micro-CT-based modeling have significantly "
    "expanded the capabilities of DEM for studying multi-physics phenomena and realistic material microstructures."
)
add_body(
    "(5) Despite ongoing challenges related to computational cost and parameter calibration, the continuous "
    "development of computational algorithms and experimental characterization techniques promises to further "
    "enhance the role of DEM in advancing the understanding of concrete fracture and damage mechanisms."
)

# ===== REFERENCES =====
add_empty()
add_heading_styled("References")

references = [
    "[1] Cundall P A, Strack O D L. A discrete numerical model for granular assemblies [J]. Geotechnique, 1979, 29(1): 47–65.",
    "[2] Bolander J E, Elias J, Cusatis G, Nagai K. Discrete mechanical models of concrete fracture [J]. Engineering Fracture Mechanics, 2021, 257: 108030.",
    "[3] Thilakarathna P S M, Kristombu Baduge K S, Mendis P, Vimonsatit V, Lee H. Mesoscale modelling of concrete – A review of geometry generation, placing algorithms, constitutive relations and applications [J]. Engineering Fracture Mechanics, 2020, 231: 106974.",
    "[4] Zhu X, Mediamartha W, Yu Z, Li Y, Xu Y, Gu X. Simulation of the mesoscale cracking processes in concrete under tensile stress by discrete element method [J]. Materials, 2025, 18(13): 2981.",
    "[5] Li F, Feng J L, Chen X. Modeling of the fracture behaviors of concrete using 3D discrete element method with softening effect [J]. Theoretical and Applied Fracture Mechanics, 2024, 133: 104597.",
    "[6] Gao W, Jia S, Zhao T, Wang Z. Discrete element modelling of damage evolution of concrete considering meso-structure of ITZ [J]. Computer Modeling in Engineering & Sciences, 2024, 139(3): 3495–3511.",
    "[7] Cui J, Wu H, Liu Z, Zhang Y, Weng M. Three-dimensional mesoscale analysis of the dynamic tensile behavior of concrete with heterogeneous mesostructure [J]. Engineering Fracture Mechanics, 2024, 310: 110457.",
    "[8] Song H, Guo N, Chen X, Xu J, Cao P, Meng Q. Mesoscale fracture modeling of four-phase concrete using a DEM-enhanced structure generation method [J]. International Journal for Multiscale Computational Engineering, 2024, 22(2): 27–48.",
    "[9] Chen Y, Yu L, Wang H, Zhao S, Lin F, Meng Q, Wu J. Fracture evolution in steel fiber reinforced concrete (SFRC) under static and dynamic loading based on DEM-FDM coupling model [J]. International Journal of Coal Science & Technology, 2025, 12: 9.",
    "[10] Ma’arif F, Gao Z, Li F. A review of the discrete element method application on concrete materials [J]. Journal of Physics: Conference Series, 2020, 1625: 012009.",
]

for ref in references:
    p = doc.add_paragraph()
    run = p.add_run(ref)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    rPr = run._r.get_or_add_rPr()
    rFonts = parse_xml(f'<w:rFonts {nsdecls("w")} w:eastAsia="SimSun"/>')
    rPr.append(rFonts)
    p.paragraph_format.line_spacing = 1.25
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.first_line_indent = Cm(-1)

# ===== Page setup for body section (last section) =====
body_section = doc.sections[-1]

# Set page size (Letter) and margins (25mm) for body section
body_section.page_width  = Cm(21.59)  # Letter width
body_section.page_height = Cm(27.94)  # Letter height
body_section.top_margin    = Cm(2.5)
body_section.bottom_margin = Cm(2.5)
body_section.left_margin   = Cm(2.5)
body_section.right_margin  = Cm(2.5)

# ===== Add page numbers in footer for body section =====
body_section.different_first_page_header_footer = False
footer = body_section.footer
footer.is_linked_to_previous = False

# Clear default footer paragraph
footer.paragraphs[0].clear()

fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Add centered page number: "- Page X -"
run_a = fp.add_run("- ")
run_a.font.size = Pt(10)
run_a.font.name = "Times New Roman"

run_b = fp.add_run()
fldChar_begin = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
run_b._r.append(fldChar_begin)

run_c = fp.add_run()
instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
run_c._r.append(instrText)

run_d = fp.add_run()
fldChar_end = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
run_d._r.append(fldChar_end)

run_e = fp.add_run(" -")
run_e.font.size = Pt(10)
run_e.font.name = "Times New Roman"

# ===== SAVE =====
output_path = "D:/cursor cc/first-cc/Zhao_Yeqi_DEM_Concrete_Fracture.docx"
doc.save(output_path)
print(f"Paper saved to: {output_path}")
