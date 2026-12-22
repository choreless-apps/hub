+++
title = "How to name split PDF files from the invoice number"
description = "Split invoices come out as invoices_1.pdf, invoices_2.pdf. A naming pattern that works, the characters Windows rejects, and how to rename by hand or a list."
date = 2026-12-22
product = "splitmark"
toolbox = "short"
+++

You split the month's invoice run and got `invoices_1.pdf`, `invoices_2.pdf`, `invoices_3.pdf` and
so on. None of those names tells you who the invoice is for, so you can't file it, find it or attach
it to an email without opening it first.

This guide shows how to choose a naming pattern, which characters to keep out of file names, and
how to rename the files with what you already have. If you haven't split the PDF yet, start with
[how to split one PDF into separate invoices](/blog/split-pdf-into-separate-invoices/).

## Why split files are only numbered

Most splitting tools cut a PDF at the pages you give them, or after every few pages. They don't
need to read what is on the page to do that, so the simplest name they can give each piece is the
original file name plus a number. The invoice number is printed **on the page**, but it is not part
of the file's name until you or a program puts it there.

## Choose a naming pattern first

Decide on one pattern before you rename anything. For invoices, **number, customer, date** works
well:

`INV-10023_Acme Ltd_2026-12-01.pdf`

- **Invoice number first**, because it is unique and it is what people quote when they ask about a
  bill. If your numbers have different lengths, pad them with zeros (`00098`, `00102`) so that they
  list in order.
- **Customer name second**, spelled the same way every time.
- **Date last**, written year-month-day (`2026-12-01`). Written this way, dates can't be read as
  month-day by mistake, and they sort in date order as text.
- **An underscore between the parts**, so you can see where one ends and the next begins.

If you mostly look files up by customer, put the customer first. What matters is that every file
follows the same order.

## Characters Windows doesn't allow in file names

Windows reserves these characters, so they can't be part of a file name
([Microsoft: Naming files](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)):

| Character | Name | Where it turns up | Use instead |
| --- | --- | --- | --- |
| `/` | forward slash | Invoice numbers such as `2026/0042`, dates such as `01/12/2026` | `-` |
| `\` | backslash | Department or job codes | `-` |
| `:` | colon | `Ref: 10023` | leave it out |
| `*` | asterisk | Footnote marks | leave it out |
| `?` | question mark | Text that didn't convert properly | the correct letter |
| `"` | double quote | Trading names in quotes | leave it out |
| `<` `>` | angle brackets | Email addresses copied with a name | leave them out |
| <code>&#124;</code> | vertical bar | Text exported from other systems | `-` |

The same Microsoft page adds two more rules that catch people out:

- Don't end a name with a **space or a full stop**. A customer such as `Birch Foods Inc.` is fine in
  the middle of a name, but not as the very last thing before you stop typing.
- Some names are reserved for Windows itself, including `CON`, `PRN`, `AUX`, `NUL`, `COM1` and
  `LPT1`, even with `.pdf` after them.

Keep names short as well. Windows has traditionally limited the **whole path**, folders included,
to 260 characters, so a long customer name inside deeply nested folders can cause trouble.

## Rename the files by hand in File Explorer

1. Copy the split files into a new folder and work on the copies.
2. In File Explorer, turn on **View > Show > File name extensions**, so you can see the `.pdf` at
   the end of each name.
3. Open the first file and note the invoice number, customer and date. Close it.
4. Click the file once and press <kbd>F2</kbd>.
5. Type the new name, keep `.pdf` at the end, and press <kbd>Enter</kbd>.
6. Repeat for the next file.

## Rename a whole batch from a CSV list with PowerShell

PowerShell is built into Windows and can do all the renaming from a two-column list: the old name
and the new name. Try it on copies first. You paste the commands into the PowerShell window, so
there is no script file to save.

**1. Go to the folder.** Put the copied PDFs in a folder of their own, open PowerShell, and type
`cd` followed by the folder's path in quotes, for example:

```powershell
cd "C:\Invoices\December"
```

**2. Make the list.** This writes `rename.csv` with every PDF's current name, ordered by the number
at the end of the name, so that `invoices_2` comes before `invoices_10`:

```powershell
Get-ChildItem *.pdf -File |
    Sort-Object { [regex]::Match($_.BaseName, '\d+$').Value -as [int] } |
    Select-Object @{ n = 'OldName'; e = { $_.Name } }, @{ n = 'NewName'; e = { '' } } |
    Export-Csv rename.csv -NoTypeInformation -Encoding UTF8 -NoClobber
```

`-NoClobber` stops a second run from overwriting a list you have already filled in.

**3. Fill in the new names.** Open `rename.csv` in Excel, type or paste each new name in the
`NewName` column, **including `.pdf`**, and save it as **CSV UTF-8 (Comma delimited)**, which keeps
accented letters intact. Leave `OldName` as it is.

**4. Preview.** This changes nothing. It only shows what would be renamed:

```powershell
Import-Csv .\rename.csv -Encoding UTF8 |
    Where-Object { $_.NewName } |
    ForEach-Object { Rename-Item -LiteralPath $_.OldName -NewName $_.NewName -WhatIf }
```

Read the preview and check that each old name is paired with the right new one.

**5. Rename.** Run the same command without `-WhatIf`:

```powershell
Import-Csv .\rename.csv -Encoding UTF8 |
    Where-Object { $_.NewName } |
    ForEach-Object { Rename-Item -LiteralPath $_.OldName -NewName $_.NewName }
```

Rows with an empty `NewName` are skipped. PowerShell won't replace an existing file: if two rows ask
for the same name, only one file gets it and you see an error for the other.

If the preview shows nothing, open `rename.csv` in Notepad. If the columns are separated by
semicolons instead of commas, add `-Delimiter ';'` after `-Encoding UTF8`.

## Other quicker ways

### Work from your billing system's invoice list

If your accounting software can export the month's invoices to a spreadsheet, you don't have to
read every name off the page. Add a column that builds the new name from the number, customer and
date, then copy each cell and paste it after pressing <kbd>F2</kbd>, or paste the whole column as
values into `NewName` in the list above. For a row with the number in
A2, the customer in B2 and the date in C2, this Excel formula builds the name:

`=A2&"_"&B2&"_"&TEXT(C2,"yyyy-mm-dd")&".pdf"`

The letters in `"yyyy-mm-dd"` are for English-language Excel; other languages use different ones.

Check the first and last few files against the list. If the files and the rows are not in the same
order, every name after the first mismatch goes on the wrong invoice.

### Name each file as you create it

If you split by [printing each invoice to a new PDF, or with Acrobat's Extract
pages](/blog/split-pdf-into-separate-invoices/), type the full name when you save it. You then
handle each invoice once instead of twice.

### Let bookmarks name the files

Open the big PDF and look at the bookmarks panel. If your billing software added one bookmark per
invoice, the free **PDFsam Basic** can split by bookmarks and use each bookmark's name as the file
name. Put `[BOOKMARK_NAME]` in the output file name setting
([PDFsam: customize output file names](https://pdfsam.org/customize-file-names/)). The result is
only as good as the bookmarks: if they say "Page 1", so will your files.

### A paid tool that reads the page

**PDFsam Visual**, a paid product, can split where the text in a chosen area changes and use that
text in the file name.

## Where this stops working

- **Typing is where mistakes happen.** For a monthly run of 200
  invoices, renaming takes an hour or more. A wrong digit or a swapped customer is easy to miss.
- **The script doesn't read your invoices.** You still have to supply every new name.
- **A list only helps if it matches.** A cancelled or missing invoice shifts every name below it.
- **No bookmarks, no automatic names** in PDFsam Basic.
- **Scanned invoices have no text to read.** Press <kbd>Ctrl</kbd>+<kbd>F</kbd> and search for a
  word you can see on the page. If nothing is found, the PDF needs OCR before any program can take
  a name from it, and reading the pages yourself is the alternative.

At that volume, people use a tool that reads the invoice number and customer from each page and
names the file from them, with a review step before anything is saved.

## Summary

| Situation | Quickest way by hand |
| --- | --- |
| A few files | <kbd>F2</kbd> in File Explorer |
| You can export an invoice list | Build names in Excel, rename with the CSV script, check the preview |
| Not split yet | Type the full name as you save each invoice |
| One bookmark per invoice | PDFsam Basic, split by bookmarks, `[BOOKMARK_NAME]` |

Whichever you use, keep the pattern fixed (number, customer, date), replace `/` in invoice numbers
and dates, and keep the original PDF until you have checked the results.
