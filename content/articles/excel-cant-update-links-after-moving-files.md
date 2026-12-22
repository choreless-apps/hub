+++
title = "Excel: “We can't update some of the links” after a move"
description = "Excel can't update links after files moved to a new server or SharePoint? Repoint them with Change source, and fix the ones hidden in names and charts."
date = 2026-12-22
product = "link-migrator"
toolbox = "short"
+++

You open a workbook after a file move and Excel says *"We can't update some of the links in your
workbook right now"*. The workbook still opens, but the figures that come from other files are not
being refreshed, so they may be out of date. This guide shows how to point those links at the new
location by hand, what to do if a source file is gone, and where links hide. The steps are for Excel
for Microsoft 365 and Excel 2016 to 2024 on Windows.

## Why it happens

A workbook link is a formula that reads from another file, such as
`='\\oldsrv\finance\[Rates.xlsx]Rates'!$B$1`. Excel stores where that file is. It uses a relative
path when it can, for example when both workbooks are in the same folder, and a full path in other
cases, such as when they are on different drives
([Microsoft: how workbook links are stored](https://support.microsoft.com/en-us/kb/328440)).

So after a move:

- A link that stored a **server name** (`\\oldsrv\...`) still asks for the old server.
- A link that stored a **drive letter** (`S:\...`) depends on that letter still leading to the same
  folders.
- A link that stored a **relative path** can keep working, if both workbooks moved together and kept
  their places relative to each other.

The same message can appear when the source hasn't moved but Excel can't reach it, for example when
you are not connected to the network share. Check that first: try opening the source file yourself.

!!! warning "Work on a copy, and don't save over good figures"
    Keep a copy of the workbook before you change its links. If Excel asks whether to update links
    and you aren't ready, **Don't Update** keeps the values the workbook already has.

## Fix the links with Change source

First find out where the source files are now. Then, in the workbook that shows the message:

1. Go to **Data > Queries and Connections > Workbook Links**. A pane lists every workbook this one
   links to.
2. Next to a source that points at the old location, select **More Commands** (**...**) and choose
   **Change source**.
3. Browse to the same file in its new location and select it.
4. Repeat for every old source in the list.
5. Select **Refresh all** at the top of the pane, check a few figures, then save.

Change source works on one linked file at a time. If a workbook pulls from eight files that all
moved, you do it eight times.

### Older versions: Edit Links

Older versions of Excel have **Data > Edit Links** instead. Select the source, click **Change
Source** and pick the file in its new location. **Check Status** shows **OK** when a source can be
found.

In current Excel, the Workbook Links command replaces Edit Links. If you prefer the old dialog, you
can add **Edit Links** back to the ribbon through **Customize the Ribbon**
([Microsoft: Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links)).

## When the source file no longer exists

Look for it before you give up: search the new server or SharePoint site for the file name, and ask
whoever did the move. A renamed or replaced file works with **Change source** too, as long as it has
the sheets and cells the formulas refer to.

If the source is really gone, you can break the link. In the Workbook Links pane, select **More
Commands** (**...**) next to the source and choose **Break links**. In older versions, use **Break
Link** in the Edit Links dialog.

!!! warning "Breaking a link can't be undone in desktop Excel"
    Every formula that used that source is replaced by its current value. The number stays, but it
    will never update again. Save a backup copy first, and note which figures are now fixed.

## Links hidden in names and charts

If the message still appears, or the old file stays in the list, a link is probably sitting somewhere
other than a cell. Microsoft says there is no automatic way to find all workbook links in a
workbook, so check these by hand.

### Defined names

Go to **Formulas > Name Manager** and read the **Refers To** column. A link shows another file name in
square brackets, such as `[Rates.xlsx]`. Select the name and correct the path in the **Refers to**
box, or delete the name if nothing uses it. Deleting a name that formulas still use breaks those
formulas.

### Chart data series

Click each series in each chart and read the formula bar. A linked series shows another workbook
inside its `=SERIES(...)` formula. To repoint it, right-click the chart, choose **Select Data**,
select the series under **Legend Entries (Series)**, click **Edit** and set **Series values** to the
right cells. Check the series name and the axis labels as well.

### Chart titles, text boxes and shapes

Click each chart title and read the formula bar. For text boxes and shapes, press
<kbd>Ctrl</kbd>+<kbd>G</kbd>, click **Special**, choose **Objects**, click **OK**, then press
<kbd>Tab</kbd> to move through them, on every sheet. Where you see another file name, type `=` in
the formula bar, select the right cell and press <kbd>Enter</kbd>.

For cell formulas and the other hiding places, see
[how to find every external link in an Excel workbook](/blog/find-external-links-excel/).

## If the new location is SharePoint

A SharePoint file has a web address, not a drive or server path. A link to it looks like this:

`='https://company.sharepoint.com/sites/Finance/Shared Documents/[Rates.xlsx]Rates'!$B$1`

- **Every full path to the old share is now wrong**, even though the files still exist.
- **Upload the source files first**, then open each dependent workbook and use **Change source** to
  select the file in its new place. Afterwards, click a linked cell and check that the formula shows
  the SharePoint address, not a path on your own PC or the old server.
- **Excel for the web** can ask you to **Trust workbook links** before it refreshes them. It can't
  refresh links to files in another organisation's tenant or another region; use desktop Excel for
  those.

## Where the manual fix stops working

Change source is quick for one workbook with two or three sources. It gets slow when:

- hundreds of workbooks point at the old server, and each must be opened and fixed;
- you don't know which workbooks are affected until someone sees the message;
- links sit in names and chart series that have to be checked one by one;
- Word and PowerPoint files link to the moved files too, which nothing in Excel will show you.

If you are still planning the move, the
[file server migration checklist](/blog/file-server-migration-checklist-office-files/) covers what
to record beforehand and how keeping the old server name working can avoid some of this. At larger
scale, people use a script or a tool that reads the files directly and rewrites old paths in one
pass.

## Summary

| Situation | What to do |
| --- | --- |
| Source moved | Data > Queries and Connections > Workbook Links > **...** > Change source |
| Older Excel | Data > Edit Links > Change Source |
| Source gone for good | Break links, after saving a backup |
| Message still appears | Check Name Manager, chart series, chart titles and shapes |
| Files now on SharePoint | Change source to the file there, then check the formula shows its web address |
