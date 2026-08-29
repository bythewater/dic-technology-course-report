"""Insert 4 figures — bottom-to-top with Selection-based insertion."""
import win32com.client, sys, os, traceback, shutil
sys.stdout.reconfigure(encoding='utf-8')

SRC = r"d:\1yanjiusheng\作业\材料工程\赵烨棋.doc"
DST = r"d:\1yanjiusheng\作业\材料工程\赵烨棋_加图表版.doc"
IMG = r"d:\1yanjiusheng\作业\材料工程"

shutil.copy2(SRC, DST)
print(f"Copied {os.path.getsize(SRC):,} → {DST}")

word = win32com.client.Dispatch('Word.Application')
word.Visible = False

wdCollapseStart = 1
wdCollapseEnd = 0
wdAlignParagraphCenter = 1
wdStory = 6
wdParagraph = 4

try:
    doc = word.Documents.Open(DST)
    sel = word.Selection

    def find_heading(text):
        """Find heading in body (skip TOC). Returns True and leaves selection on heading."""
        # Skip TOC: set selection start to paragraph 70
        sel.SetRange(doc.Paragraphs(70).Range.Start,
                     doc.Paragraphs(70).Range.Start)
        find = sel.Find
        find.Text = text
        find.Forward = True
        find.Format = False
        if not find.Execute():
            print(f"  FAIL: '{text[:50]}' not found")
            return False
        return True

    def ins_pic_before(heading_text, img_file, caption, w=15.0):
        """Insert image+caption in NEW paragraph BEFORE heading."""
        if not find_heading(heading_text):
            return False
        sel.Collapse(wdCollapseStart)
        sel.InsertParagraphBefore()  # Creates empty paragraph above heading
        sel.MoveUp(wdParagraph, 1)   # Move into the new paragraph
        # Set paragraph style to body text
        sel.Style = '正文'
        # Insert image
        shape = sel.InlineShapes.AddPicture(
            os.path.join(IMG, img_file), False, True)
        shape.Width = w * 28.35
        # Move after image, add caption
        sel.Collapse(wdCollapseEnd)
        sel.TypeText(" " + caption)
        sel.ParagraphFormat.Alignment = wdAlignParagraphCenter
        sel.Font.Size = 9
        sel.Font.Name = "宋体"
        print(f"  OK: {caption[:50]}")
        return True

    def ins_pic_after(heading_text, img_file, caption, w=15.0):
        """Insert image+caption in NEW paragraph AFTER heading."""
        if not find_heading(heading_text):
            return False
        sel.Collapse(wdCollapseEnd)
        sel.InsertParagraphAfter()
        sel.MoveDown(wdParagraph, 1)  # Move into the new paragraph
        sel.Style = '正文'
        shape = sel.InlineShapes.AddPicture(
            os.path.join(IMG, img_file), False, True)
        shape.Width = w * 28.35
        sel.Collapse(wdCollapseEnd)
        sel.TypeText(" " + caption)
        sel.ParagraphFormat.Alignment = wdAlignParagraphCenter
        sel.Font.Size = 9
        sel.Font.Name = "宋体"
        print(f"  OK: {caption[:50]}")
        return True

    # Insert bottom-to-top to avoid index shifting
    # 4/4: Fig3 after Chapter 3 (bottommost first)
    print("1/4 Fig3: 文献统计 (after Chapter 3)")
    ins_pic_after("第三章 存在问题与挑战",
                  "fig3_stats.png",
                  "图3 氢致脆断研究文献统计分析（基于本文引用文献）")

    # 3/4: Table1 before 2.2.3
    print("2/4 Table1: 模型对比 (before 2.2.3)")
    ins_pic_before("2.2.3 关于氢脆敏感性影响因素与工程防控对策研究",
                   "fig_table.png",
                   "表1 氢致脆断主要数值模拟模型对比", w=16.0)

    # 2/4: Fig2 before 2.1.2
    print("3/4 Fig2: 机理示意图 (before 2.1.2)")
    ins_pic_before("2.1.2 关于氢致脆断数值模拟中的关键问题研究",
                   "fig1_mechanism.png",
                   "图2 氢致脆断四大经典机理示意图")

    # 1/4: Fig1 before Chapter 2 (topmost last)
    print("4/4 Fig1: 研究框架 (before Chapter 2)")
    ins_pic_before("第二章 氢致脆断研究发展现状与关键技术",
                   "fig2_framework.png",
                   "图1 氢致脆断研究框架与技术路线")

    # TOC
    print("\nUpdating TOC...")
    if doc.TablesOfContents.Count > 0:
        doc.TablesOfContents(1).Update()
    doc.Fields.Update()

    doc.SaveAs(DST)
    shapes = doc.InlineShapes.Count
    paras = doc.Paragraphs.Count
    print(f"Saved: {shapes} InlineShapes, {paras} paragraphs, "
          f"{os.path.getsize(DST):,} bytes")

    doc.Close(False)
    word.Quit()

except Exception as e:
    print(f"Error: {e}")
    traceback.print_exc()
    try:
        doc.Close(False)
        word.Quit()
    except:
        pass

# Verify
print("\n=== Verification ===")
word2 = win32com.client.Dispatch('Word.Application')
word2.Visible = False
doc2 = word2.Documents.Open(DST)
sc = doc2.InlineShapes.Count
pc = doc2.Paragraphs.Count
print(f"Images: {sc}, Paragraphs: {pc}, Size: {os.path.getsize(DST):,}")

for i in range(1, sc + 1):
    s = doc2.InlineShapes(i)
    sr = s.Range
    for j in range(1, pc + 1):
        if doc2.Paragraphs(j).Range.Start == sr.Paragraphs(1).Range.Start:
            text = doc2.Paragraphs(j).Range.Text.strip()[:120]
            print(f"  IMG{i}: {s.Width/28.35:.1f}x{s.Height/28.35:.1f}cm P{j}: {text}")
            break

if sc == 4:
    print("\nOK: Exactly 4 images, no duplicates")
else:
    print(f"\nWARNING: Expected 4, got {sc}")

# Brief structure check
print("\nNearby headings:")
for j in range(max(1, pc - 5), pc + 1):
    t = doc2.Paragraphs(j).Range.Text.strip()
    s = doc2.Paragraphs(j).Style.NameLocal
    if t or '标题' in s:
        print(f"  P{j} [{s}]: {t[:100]}")

doc2.Close(False)
word2.Quit()
print("Done.")
