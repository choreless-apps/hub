+++
title = "How to split one PDF into separate invoices"
description = "Your billing system gave you one PDF with all the invoices. Three ways to split it into one file per invoice by hand, and why 'every 2 pages' fails."
date = 2026-12-21
product = "splitmark"
toolbox = "short"
+++

Your billing or accounting software exported one PDF with all of this month's invoices stuck
together, and each customer needs only their own. Splitting the file is easy. Splitting it **in the
right places** is the hard part, because invoices rarely have the same number of pages.

This guide shows three ways to do it without buying anything new, what each one does well, and
where each one stops being practical. You need no technical knowledge, only a list of where each
invoice starts.

## Why "split every N pages" goes wrong

Most splitting tools can cut a PDF after every page, or after every 2, 3 or 4 pages. That works
only when every document is the same length.

Take a run of 20 invoices on 39 pages, where each invoice is 1 to 3 pages. The first four look like
this:

| Invoice | Pages in the big PDF |
| --- | --- |
| 1 | 1 |
| 2 | 2 to 3 |
| 3 | 4 to 6 |
| 4 | 7 |

Split this PDF "every 2 pages" and you get pages 1 to 2, 3 to 4, 5 to 6, 7 to 8. The first file
holds invoice 1 **and the first page of invoice 2**. The second file has the end of invoice 2 and
the start of invoice 3. Every file after the first invoice is cut in the wrong place, and nothing
warns you: each file looks like a normal PDF. (The page counts above are an example, not a real
run.)

What you need is the **page range of each invoice**: where it starts and where it ends. All three
methods below come down to that.

!!! note "Before you start"
    Work on a copy of the PDF, and keep the original. Then write down where each invoice starts:
    scroll through the PDF and note the page number of each first page, such as *1, 2, 4, 7, ...*.
    Each invoice ends on the page before the next one starts, so for starts at 1, 2, 4 and 7 the
    ranges are 1, 2-3, 4-6 and 7 (the last one runs to the final page of the PDF).

## Method 1: Print the pages you want to a new PDF

Any program that opens PDFs can "print" to a new PDF file, so nothing needs installing. On Windows,
the printer is called **Microsoft Print to PDF**. Browsers such as Chrome and Edge also have their
own **Save as PDF** option.

1. Open the big PDF and press <kbd>Ctrl</kbd>+<kbd>P</kbd>.
2. As the printer, choose **Microsoft Print to PDF** (or **Save as PDF** in a browser).
3. Set the pages to print to one invoice's range, such as `4-6`.
4. Click **Print** (or **Save**), and give the new file a name, such as the invoice number.
5. Repeat from step 1 for the next invoice.

This costs nothing and works on any Windows PC. The limits: every invoice means going through the
whole dialog again, so 20 invoices means 20 rounds, and the printed copy can differ from the
original (the file may be larger, and bookmarks and form fields are usually not kept).

## Method 2: A free desktop splitter (PDFsam Basic)

**PDFsam Basic** is a free program for Windows, macOS and Linux. According to its own website, it is
open source (AGPL licence), adds no watermarks, has no file size limit, and works on your own
computer, so your files are never uploaded and no internet connection is needed.

1. Download PDFsam Basic from its own website, pdfsam.org, and install it.
2. Open the **Split** tool and drag in the PDF.
3. Choose to split **by page numbers**. This lets you give a list of page numbers where each new
   file begins, or split every "n" pages.
4. Enter your list from the box above.
5. Set a name for the output files, then click **Run**.

Instead of one dialog per invoice, you type the list once and get all the files in one go. For
names, the program offers placeholders such as `[FILENUMBER]`, which numbers the files. That is
not your invoice number, so you will still have to rename each file by hand.

Check the first run: open the first few files and confirm that each one holds exactly one invoice.
The program cuts where you tell it to, so a typo in the list cuts in the wrong place.

!!! note "A paid sibling that splits by text"
    The same makers sell **PDFsam Visual**, a paid product (subscription or perpetual licence) that
    can start a new file whenever the text in a chosen area changes, such as an invoice number, and
    name files from that text. If you split often, it is worth a look. PDFsam Basic does not do this.

## Method 3: Adobe Acrobat Pro

If your company already has **Adobe Acrobat Pro**, it has two tools for this. Adobe doesn't clearly
say whether the cheaper Standard version has them, so check yours.

**Split** (All tools > Organize pages > Split) cuts a PDF by number of pages, by file size, or at
top-level bookmarks. "By number of pages" is the same fixed cut as "every N pages" above, so it
fails on invoices of different lengths. It is useful only if your billing software adds a
bookmark for each invoice, which you can check in the bookmarks panel.

**Extract pages** works for any invoice length:

1. Open the PDF in Acrobat and open the page thumbnails.
2. Click the first page of an invoice, hold <kbd>Shift</kbd> and click its last page. For pages that
   are not next to each other, hold <kbd>Ctrl</kbd> instead.
3. Choose **Extract pages**. Leave **Delete pages after extracting** unticked to keep the original
   intact.
4. Save the new PDF with the invoice's name, then repeat for the next invoice.

As in method 1, that is one round per invoice. Extracting also can be blocked: the person who made
a PDF can set its security so that pages can't be extracted.

## What to avoid: free online splitters

Many websites split PDFs for free. They work by **uploading your file** to their servers. An
invoice run contains names, addresses, amounts and sometimes bank details that your customers
expect you to protect, and your company's data policy may not allow third-party uploads. If you do
use one, read its privacy policy and how long it keeps files first. For invoices, a program on your
own computer (methods 1 to 3) is the safer choice.

## Where the manual methods stop working

All three methods depend on **you** finding the start of every invoice, and then doing one of two
things for each: one dialog per invoice (methods 1 and 3), or one long list where one typo cuts
every file after it in the wrong place (method 2). Then every file still needs a proper name, by
hand, usually from the invoice number printed on its first page.

- For 20 invoices this is a tedious half-hour. For a monthly run of 200, it's long and easy to get
  wrong, and a mistake shows up only when a customer receives someone else's page.
- If a PDF is a **scan** (a picture of paper), no tool can read where invoices start from the text.
  To check, press <kbd>Ctrl</kbd>+<kbd>F</kbd> in your PDF reader and search for a word you can see
  on the page. If nothing is found, the PDF has no text layer and needs OCR first, for example
  All tools > Scan & OCR in Adobe Acrobat.

At that scale, people use a tool that reads each page's text, finds where a new invoice begins
(for example where the invoice number changes) and names each file from it.

## Summary

| Method | Cost | Handles invoices of different lengths? | Main limit |
| --- | --- | --- | --- |
| Print to PDF | Free (built into Windows) | Yes, one range at a time | One round per invoice; file names by hand |
| PDFsam Basic | Free, open source | Yes, from your page list | You write the list; one typo shifts every cut; names by hand |
| Acrobat Pro: Extract pages | Paid | Yes, one invoice at a time | One round per invoice; Split by pages has the "every N pages" problem |
| Online splitters | Free | Depends | Your invoices are uploaded to someone else's server |
