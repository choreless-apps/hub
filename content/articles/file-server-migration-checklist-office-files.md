+++
title = "File server migration checklist for linked Office files"
description = "What to do before, during and after a file server move so linked Excel, Word and PowerPoint files keep working. A by-hand checklist for IT admins and MSPs."
date = 2026-12-22
product = "link-migrator"
toolbox = "short"
+++

You are moving a file server, or moving shares to SharePoint. The files will arrive intact, and then
someone opens a workbook and gets *"We can't update some of the links in your workbook right now"*,
a Word document hangs while it looks for the old server, or a hyperlink opens an error.

This checklist is for the IT admin or MSP technician running the move. It covers linked Excel, Word
and PowerPoint files in three parts, before, during and after, using only Windows and Office.

## Why a move breaks linked files

Office files store where the things they link to are: workbook links, hyperlinks, linked pictures
and objects, and the templates Word documents were created from. Moving the target doesn't rewrite
what is stored.

Two details decide what breaks:

- **Some Excel links are relative.** Excel creates workbook links as relative paths whenever it can,
  and those stay intact only if the two workbooks stay in the same place relative to each other. A
  link to a source on a different drive is stored as a full path.
  ([Microsoft: Description of workbook link management and storage](https://support.microsoft.com/en-us/kb/328440))
- **Drive letters and server names both occur.** A workbook link made over a mapped drive uses the
  drive letter (`S:\Finance`). Office hyperlinks, on the other hand, can store the UNC path
  (`\\oldsrv\finance`) even when they display the drive letter.
  ([Microsoft: Mapped drive hyperlinks](https://learn.microsoft.com/troubleshoot/microsoft-365-apps/excel/network-mapped-drive-hyperlinks-unc))

So search for, and map, both forms.

## Before the move

### Find what points at the old server

List the shares on the old server with `Get-SmbShare`, and note which drive letters your logon
scripts and Group Policy map to them. Then check the files on those shares, and on any other share
whose files might link to them:

- **Excel workbook links:** open **Data > Queries and Connections > Workbook Links**. Then search
  with <kbd>Ctrl</kbd>+<kbd>F</kbd> (**Within: Workbook**, **Look in: Formulas**) for the server name
  and for each drive letter, such as `S:\`. Links can also sit in defined names, shapes, chart titles
  and chart series: see
  [how to find every external link in an Excel workbook](/blog/find-external-links-excel/).
- **Hyperlinks in Excel:** right-click each one and choose **Edit Link** or **Edit Hyperlink** to read
  the address. Also search formulas for `HYPERLINK(`.
- **Word hyperlinks and linked objects:** press <kbd>Alt</kbd>+<kbd>F9</kbd> to show field codes and
  look at the `HYPERLINK` and `LINK` fields. For a linked object, you can also right-click it and
  choose **Linked Object > Links**.
- **Word templates:** **File > Options > Add-ins**, set **Manage** to **Templates** and click **Go**.
  The box shows the attached template.
- **PowerPoint linked pictures and objects:** **File > Info**, then **Edit Links to Files** under
  **Related Documents**.

Note each file that needs a change. That is your work list.

([Microsoft: Manage workbook links](https://support.microsoft.com/en-us/office/find-links-external-references-in-a-workbook-fcbf4576-3aab-4029-ba25-54313a532ff1),
[Work with links in Excel](https://support.microsoft.com/en-us/Excel/work-with-links-in-excel),
[Link or embed a PowerPoint slide in a Word document](https://support.microsoft.com/en-US/PowerPoint/link-or-embed-a-powerpoint-slide-in-a-word-document),
[Update or remove a broken link](https://support.microsoft.com/en-us/powerpoint/update-or-remove-a-broken-link-to-an-external-file))

### Write one old-to-new map

Put every old location and its new one in a single table, and have everyone who fixes files use it:

| Old | New |
| --- | --- |
| `\\oldsrv\finance` | `\\newsrv\fin` |
| `S:\Finance` | `\\newsrv\fin` |
| `\\oldsrv\templates` | `\\newsrv\templates` |

Include each way people reach a share: drive letters, the short server name, the full DNS name and
any older alias. For SharePoint, the new side is a web address.

### Back up and work on copies

Back up the files you will change, and check that you can restore one. Try every fix on copies first,
especially anything done with Find and Replace.

## During the move

### Keep the folder layout

Move linked folders together and keep their structure. Relative Excel links between them then still
work, and each line of your map stays a simple swap of the front of the path.

### Keep the old name alive for a while

If the old server name still leads to the files, stored paths keep working while you repoint them.
The share and folder names after it must still match.

- **Don't rely on a DNS CNAME alone.** Microsoft documents that SMB shares can fail to open through
  one.
  ([Microsoft: SMB share access through a DNS CNAME alias](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/dns-cname-alias-cannot-access-smb-file-server-share))
- **Use a computer name alias** instead: `netdom computername <name> /add:<alias>` on the new
  server's computer account. The old name has to be free first.
  ([Microsoft: Using computer name aliases](https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/using-computer-name-aliases-in-place-of-dns-cname-records/259064))
- **Or use DFS Namespaces root consolidation**, which has its own requirements and limits. They are
  covered in the
  [Windows Server 2016 guide](/blog/windows-server-2016-end-of-support-office-links/).

An alias does nothing for drive letters that are no longer mapped, or for a move to SharePoint. Set
a date to remove it, so the repointing gets done.

## After the move

### Repoint the links in each app

- **Excel workbook links:** **Data > Queries and Connections > Workbook Links**, then
  **More Commands (...) > Change source** next to the old source.
- **Excel hyperlinks:** right-click, **Edit Link** or **Edit Hyperlink**, one at a time. For
  `HYPERLINK()` formulas, edit the formula.
- **Word hyperlinks:** press <kbd>Alt</kbd>+<kbd>F9</kbd>, use **Find and Replace** to change the old
  path inside the `HYPERLINK` fields, then press <kbd>Ctrl</kbd>+<kbd>A</kbd> and <kbd>F9</kbd> to
  update the fields, and <kbd>Alt</kbd>+<kbd>F9</kbd> to hide the codes.
- **Word linked objects:** with field codes showing, change the file path in the `LINK` field, then
  update it with <kbd>F9</kbd>. Field paths are written with **double backslashes**
  (`\\\\newsrv\\fin\\Rates.xlsx`), so search and replace in that form.
  ([Microsoft: Link field](https://support.microsoft.com/en-us/word/field-codes-link-field))
- **Word templates:** **File > Options > Add-ins > Manage: Templates > Go**, then **Attach** and pick
  the template in its new location, or Normal.dotm. Save the document.
- **PowerPoint:** **File > Info > Edit Links to Files**, select the link, **Change Source**, pick the
  file in its new location, then **Update now**.

### Test a sample from every team

Finance, HR and sales link files in different ways, so take a few real files from each. Test from a
client PC as an ordinary user:

1. Excel workbooks open and update without the *"We can't update some of the links"* warning, and the
   values are right.
2. Word documents open without waiting on *"Contacting"* the old server.
3. Hyperlinks open the right file.
4. Linked charts and pictures in Word and PowerPoint update from the new location.

A test can pass only because the alias or the old server is still answering. Run it again after that
is switched off.

## Where the manual fix stops working

Every step above is for one file at a time, and several are per item: Excel hyperlinks and
PowerPoint links are edited individually, and Excel's shapes and chart series are checked one by one.
For a team folder that is manageable. For a department with thousands of files it is days or weeks of
work, and the files you miss turn up as warnings after the move. At that size you need a script or a
tool that reads the files directly and applies your map to a whole folder.

## Summary

| When | Check |
| --- | --- |
| Before | Find links to the old server: workbook links, hyperlinks, linked objects, Word templates |
| Before | One old-to-new map, with drive letters and server names |
| Before | Backup taken and tested; fixes tried on copies |
| During | Folder layout kept |
| During | Old name kept alive with a computer name alias or DFS, not a plain CNAME |
| After | Links repointed in Excel, Word and PowerPoint |
| After | Sample from every team tested, again once the alias is gone |
