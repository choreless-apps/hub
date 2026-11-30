+++
title = "How to find every external link in an Excel workbook"
description = "Excel's Workbook Links pane shows which files a workbook links to, not where. Find every link in formulas, names, objects and charts, step by step."
date = 2026-12-01
product = "link-migrator"
toolbox = "short"
+++

Excel warns that a workbook has links to other files, or says *"We can't update some of the links
in your workbook right now"*, and you want to know where those links are. Or a file server is about
to move, and you need a list of everything that will break. Excel's Workbook Links pane tells you
**which** files a workbook depends on, but not **where** in the workbook each link sits.

This guide shows where links to other workbooks can hide and how to check each place by hand, with
nothing but Excel. The steps are for Excel for Microsoft 365 and Excel 2016 to 2024 on Windows.

## Why links are hard to find

A link to another workbook is any reference that includes another file's name, such as
`='\\oldsrv\finance\[Rates.xlsx]Rates'!$B$1`. Excel lets you put that reference in many places, and
it keeps no single list of where it used them. Microsoft's own help says so:

> "There is no automatic way to find all workbook links in a workbook. You need to look differently
> in formulas, defined names, objects (like text boxes or shapes), chart titles, and chart data
> series."
> ([Microsoft Support: Manage workbook links](https://support.microsoft.com/en-us/office/find-links-external-references-in-a-workbook-fcbf4576-3aab-4029-ba25-54313a532ff1))

So the method is: get the list of linked files first, then check each of the five places, then the
two related kinds of link that break the same way.

!!! note "Before you start"
    Work on a copy of the workbook, and unhide any hidden sheets (right-click a sheet tab >
    **Unhide**). Some checks below only look at the sheet you have open.

## Step 1: See which files the workbook links to

Go to **Data > Queries and Connections > Workbook Links**. The pane lists every workbook this one
links to. Older versions of Excel have **Data > Edit Links** in the same place, and its **Check
Status** button shows whether each source can still be found.

Write down the file names: they are what you search for in the next steps. The pane's **Find next**
command jumps to a place that uses the selected workbook, which helps, but keep going through the
steps below: as Microsoft says, there is no automatic way to find them all.

## Step 2: Formulas in cells

1. Press <kbd>Ctrl</kbd>+<kbd>F</kbd> and click **Options**.
2. In **Find what**, type `.xl`. Every Excel file type starts with it (`.xlsx`, `.xlsm`, `.xls`,
   `.xlsb`), so this catches links to any of them.
3. Set **Within** to **Workbook** and **Look in** to **Formulas**.
4. Click **Find All**.

Every cell whose formula mentions another Excel file is listed, with its sheet, cell and formula.
Click a row to jump to the cell. Clicking a column heading sorts the list, which groups the links by
file or by sheet.

This also finds `HYPERLINK()` formulas that point at Excel files, because their address is part of
the formula.

## Step 3: Defined names

A name can refer to a range in another workbook, and then every formula that uses the name depends
on that file, even though the formula itself (say `=FxRate*100`) shows no file name. Step 2 can't
find these.

1. Go to **Formulas > Name Manager**.
2. Read the **Refers To** column. A link shows the other file's name in square brackets, such as
   `[Rates.xlsx]`.

Widen the column, or click a name and read the **Refers to** box at the bottom, if the paths are
long.

## Step 4: Shapes, text boxes and other objects

A text box or shape can show the value of a cell, including a cell in another workbook.

1. Press <kbd>Ctrl</kbd>+<kbd>G</kbd>, click **Special**, choose **Objects** and click **OK**. Every
   object on the **current sheet** is selected.
2. Press <kbd>Tab</kbd> to move from one object to the next, and read the formula bar each time. A
   link looks like `='\\oldsrv\finance\[Rates.xlsx]Rates'!$A$1`.
3. Repeat on every sheet.

If Excel reports that no objects were found, that sheet has none.

## Step 5: Chart titles

A chart title can be linked to a cell. Click the title and read the formula bar: a link to another
workbook shows the file name in square brackets. Do the same for every chart, on every sheet.

## Step 6: Chart data series

Each data series in a chart has its own formula, `=SERIES(...)`, which can point at another
workbook.

1. Click the chart, then click one of its series (the bars, line or slices). Or, on the chart's
   **Format** tab, pick the series from the **Chart Elements** list in the **Current Selection**
   group.
2. Read the `SERIES` formula in the formula bar and look for a file name in square brackets.
3. Repeat for every series in every chart.

## Two more kinds of link that break the same way

These aren't workbook links and the Workbook Links pane doesn't list them, but when files move to a
new server they break just the same.

### Hyperlinks to files

A hyperlink inserted with **Insert > Link** stores the address of the file it opens.
**Find doesn't search hyperlink addresses**, so these have to be checked one by one: right-click
the cell and choose **Edit Hyperlink** to see the address.

### Queries and data connections

A Power Query query or another data connection can read from a file on a share. Go to **Data > Get
Data > Data Source Settings** and choose the option for data sources in the current workbook: it lists every file and
folder the workbook's queries read from. **Data > Queries and Connections** shows the queries
themselves.

## Check without opening Excel: look inside the file

An `.xlsx` or `.xlsm` file is a ZIP folder of XML files, and links to other workbooks are stored in
it as separate parts
([Microsoft: Structure of a SpreadsheetML document](https://learn.microsoft.com/en-us/office/open-xml/spreadsheet/structure-of-a-spreadsheetml-document)).
That gives you a second, independent list of the linked files:

1. Copy the workbook. In File Explorer, turn on **View > Show > File name extensions**.
2. Rename the copy from `.xlsx` to `.zip` and open it.
3. Open the `xl\externalLinks\_rels` folder. There is one file per linked workbook
   (`externalLink1.xml.rels`, `externalLink2.xml.rels` and so on). Open each in Notepad: the
   `Target="..."` value is the path Excel stored for that workbook.
4. Hyperlinks are in `xl\worksheets\_rels`, one file per sheet, as entries with
   `TargetMode="External"`.

If there is no `externalLinks` folder, the workbook has no links to other workbooks. This works
only for `.xlsx` and `.xlsm`: the older `.xls` and the binary `.xlsb` formats aren't ZIP folders.
It shows which files are linked, not which cell or chart uses them; for that you still need
steps 2 to 6.

## Where the manual method stops working

Every step above is for **one workbook**, and three of them are per sheet or per chart:

- Objects are found one sheet at a time, and each must be tabbed through.
- Every chart title and every series has to be clicked and read.
- Hyperlinks have to be opened one at a time.

For one workbook with a handful of sheets that takes a few minutes. For a finance share with 300
workbooks, many with charts, it's days, and it's easy to miss one, which then shows up after the
move as a warning or a stale number. Word and PowerPoint files can link to the same files too
(linked objects, hyperlinks and, for Word, the attached template), and none of the steps above
covers them.

At that scale people use a script or a dedicated tool that reads the files directly, the same idea
as looking inside the ZIP, across a whole folder at once.

## Summary

| Where | How to check |
| --- | --- |
| Linked files (the list) | Data > Queries and Connections > Workbook Links |
| Cell formulas | <kbd>Ctrl</kbd>+<kbd>F</kbd>, Options, `.xl`, Within: Workbook, Look in: Formulas, Find All |
| Defined names | Formulas > Name Manager, Refers To |
| Shapes and text boxes | <kbd>Ctrl</kbd>+<kbd>G</kbd> > Special > Objects, then <kbd>Tab</kbd> through them, per sheet |
| Chart titles | Click each title, read the formula bar |
| Chart data series | Click each series, read its `SERIES` formula |
| Hyperlinks | Right-click > Edit Hyperlink, one at a time |
| Queries | Data > Get Data > Data Source Settings |
| Without Excel | Rename a copy to `.zip`, read `xl\externalLinks\_rels` |
