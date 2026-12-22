# Sources for the manual fixes on product pages

Checked 2026-11-26 against vendor documentation. Re-check when Excel, Word or Acrobat menus change.
Each item lists the problem `id` in `content/site.toml`.

| Problem id | Claim | Source | Status |
| --- | --- | --- | --- |
| cant-update-links | Data > Queries and Connections > Workbook Links; More Commands (...) > Change source; "The legacy Edit Links command is replaced by the Workbook Links command" | [Microsoft: Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links) | Confirmed |
| cant-update-links | Error text "We can't update some of the links in your workbook right now" | [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/5193663/we-cant-update-some-of-the-links-in-your-workbook) | Confirmed |
| cant-update-links | Change source redirects every reference to that source | [Microsoft Q&A: Excel links](https://learn.microsoft.com/en-us/answers/questions/6035271/excel-links); Link Migrator help | Confirmed (Q&A, not the support article) |
| find-hidden-links | "There is no automatic way to find all workbook links in a workbook"; Ctrl+F > Options > `.xl`, Within: Workbook, Look in: Formulas, Find All; Name Manager; Ctrl+G > Special > Objects; chart titles; chart series | [Microsoft: Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links) | Confirmed |
| word-opens-slowly | Missing network template makes Word wait ("Contacting {server}, press ESC"); fix via File > Options > Add-ins > Manage: Templates > Go, or Developer > Document Template; Attach | [Microsoft Q&A 1](https://learn.microsoft.com/en-us/answers/questions/4960855/word-attempts-to-connect-to-a-server-that-no-longe), [Microsoft Q&A 2](https://learn.microsoft.com/en-us/answers/questions/4801040/opening-a-word-file-when-attached-template-is-miss) | Confirmed (community answers; no current support article) |
| hyperlinks-old-server | Word: Alt+F9, Find and Replace in HYPERLINK fields, then update fields with F9 or the change doesn't stick | [Microsoft Q&A: hyperlink replace not working](https://learn.microsoft.com/en-us/answers/questions/4825908/hyperlink-replace-not-working), [Office Watch](https://office-watch.com/2022/find-replace-links-word-documents) | Confirmed |
| hyperlinks-old-server | Excel's Find and Replace doesn't search hyperlink addresses (macro or add-in needed) | [Microsoft Q&A](https://learn.microsoft.com/en-us/answers/questions/4923693/find-and-replace-multiple-hyperlinks-in-excel-2016), [Tech Community](https://techcommunity.microsoft.com/discussions/excelgeneral/doing-a-search-and-replace-on-all-embedded-hyperlinks-in-a-spreadsheet/4457959) | Confirmed |
| sharepoint-migration-links | PowerPoint: File > Info > Edit Links to Files > Change Source works for linked pictures and OLE objects | [Microsoft: Update or remove a broken link](https://support.microsoft.com/en-us/powerpoint/update-or-remove-a-broken-link-to-an-external-file) | Confirmed |
| split-pdf-into-invoices | Acrobat: All tools > Organize pages > Split; Split by number of pages, file size, top-level bookmarks | [Adobe: Split PDFs](https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/split-pdfs.html) (search snippet; page refuses automated fetches) | Confirmed. Pro has it; Adobe doesn't clearly say whether Standard does, so the page says "Acrobat Pro" |
| scanned-pdf-wont-split-by-text | Acrobat: All tools > Scan & OCR adds a searchable text layer | [Adobe: Recognize text in scanned PDFs](https://helpx.adobe.com/acrobat/desktop/create-documents/scan-documents-to-pdfs/recognize-text.html) | Confirmed |

## windows-server-2016-end-of-support-office-links (article, checked 2026-12-21)

| Claim | Source | Status |
| --- | --- | --- |
| Windows Server 2016 Extended End Date `1/13/2027 6:59:59 AM`; page says dates are Pacific time; ESU Year 1 to 3 rows (Year 1: 13 Jan 2027 to 11 Jan 2028) | [Microsoft: Windows Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016) | Confirmed. Page doesn't explain the 12 vs 13 January difference |
| End of support 12 January 2027; ESU through Azure Arc up to three years through 2030; configurable from 3 Aug 2026; billing from 13 Jan 2027; agent 1.62+; Standard and Datacenter; Software Assurance (or SPLA / Server Subscription) | [Microsoft: Prepare to deliver ESUs through Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/prepare-extended-security-updates) | Confirmed. Price not stated anywhere I read |
| Server 2016 = version 1607, OS build 14393, end of updates 2027-01-12 | [Microsoft: Windows Server release information](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info) | Confirmed |
| `Get-ComputerInfo -Property "*version"` returns OsVersion; cmdlet introduced in Windows PowerShell 5.1 | [Get-ComputerInfo](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-computerinfo) | Confirmed. Page doesn't state it runs on Server 2016 |
| `systeminfo [/s computer ...]` syntax | [systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo) | Syntax confirmed. Output field names (OS Name, OS Version) not on the page |
| Get-SmbSession returns ClientComputerName, ClientUserName, NumOpens, SecondsIdle (current sessions); Get-SmbShare lists shares and Path | [Get-SmbSession](https://learn.microsoft.com/en-us/powershell/module/smbshare/get-smbsession), [Get-SmbShare](https://learn.microsoft.com/en-us/powershell/module/smbshare/get-smbshare) | Confirmed. No admin-rights note on either page |
| Audit File Share: event 5140, source IP/port and user, audits all shares | [Audit File Share](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-file-share) | Confirmed. Event 5140 field page not read |
| CNAME to SMB share fails (error texts, missing SPN); fix: `Netdom computername <name> /add:<Alias>`; applies to Windows 10/11/Server 2016+ clients | [Microsoft: SMB share access through DNS CNAME alias](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/dns-cname-alias-cannot-access-smb-file-server-share) | Confirmed |
| netdom alias registers A record and SPNs; needs DC connection and write to msDS-AdditionalDnsHostName; fails if alias belongs to another machine; `/enum`, `setspn -l` | [Tech Community: computer name aliases](https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/using-computer-name-aliases-in-place-of-dns-cname-records/259064) | Confirmed (2017 post, updated 2023). "Old name must be freed first" is my reading of the "already belongs to another machine" error |
| DFS Namespaces: folder targets, referral | [DFS Namespaces overview](https://learn.microsoft.com/en-us/windows-server/storage/dfs-namespaces/dfs-overview) | Confirmed |
| Root consolidation: stand-alone only, not on a DC, CNAME step, `ServerConsolidationRetry` + restart Dfs, no multiple namespace servers, cutover, other uses of old name stop working | [How to use DFS Namespaces with Azure Files](https://learn.microsoft.com/azure/storage/files/files-manage-namespaces) | Confirmed, but the page is written for Azure Files migrations |
| Excel: Update/Don't Update prompt, Change source, Check Status | [Manage workbook links](https://support.microsoft.com/en-us/office/find-links-external-references-in-a-workbook-fcbf4576-3aab-4029-ba25-54313a532ff1) | Confirmed |
| PowerPoint: File > Info > Related Documents > Edit Links to Files; Change Source; Update now | [Update or remove a broken link](https://support.microsoft.com/en-us/powerpoint/update-or-remove-a-broken-link-to-an-external-file) | Confirmed |

Left out because no vendor page confirmed it: the Word menu path for linked objects (Edit Links to Files in Word), whether Excel keeps cached values when a source is missing, the exact Excel warning wording for a missing source (the "can't update some of the links" text is from the Microsoft Q&A already listed above), `winver`, `Get-SmbOpenFile`, ESU prices, and any ESU route other than Azure Arc.

## split-pdf-into-separate-invoices (article, checked 2026-12-21)

| Claim | Source | Status |
| --- | --- | --- |
| PDFsam Basic: free, open source, AGPL, no watermarks, no size limit, runs locally (no upload, no internet), Windows/macOS/Linux; tools: merge, split, mix, rotate, extract pages, insert pages | [PDFsam Basic](https://pdfsam.org/pdfsam-basic/) | Confirmed (page read) |
| PDFsam split: split at every page, even/odd pages, custom list of page numbers, or every "n" pages; by size; by bookmarks; output name placeholders such as [FILENUMBER] | [PDFsam: Split PDF](https://pdfsam.org/pdf-split/) | Confirmed. The page doesn't say whether a listed number is where a file ends or begins, so the article doesn't say either |
| PDFsam Visual: splits when text in a chosen area changes; [TEXT] names files; paid (subscription per user per year, or perpetual); 14-day trial | [Split by text](https://pdfsam.org/split-by-content/), [Download and prices](https://pdfsam.org/download-pdfsam-visual/) | Confirmed. Prices not stated in the page text I could read, so the article gives none |
| Acrobat: All tools > Organize pages > Split by pages, size, top-level bookmarks | [Adobe: Split PDFs](https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/split-pdfs.html) | Search snippet only (Adobe refuses automated fetches) |
| Acrobat Extract pages: select thumbnails (Shift for a run, Ctrl for separate pages), Extract pages; options "Delete pages after extracting" and "Extract pages as separate files"; unticked keeps original; author's security settings can block extraction | [Adobe: Extract pages](https://helpx.adobe.com/acrobat/desktop/edit-documents/organize-pages/extract-pages.html) | Search snippet only. Menu wording may differ by Acrobat version |
| Microsoft Print to PDF: Ctrl+P, printer "Microsoft Print to PDF", Print, save dialog | [Microsoft Q&A: Cannot Print to PDF from Edge](https://learn.microsoft.com/en-us/answers/questions/6019407/cannot-print-to-pdf-from-edge-browser) | Community answer (search snippet), no support.microsoft.com article found |
| Browser "Save as PDF" in the print dialog (Edge) | [Microsoft Q&A: Edge Print to PDF](https://learn.microsoft.com/en-us/answers/questions/882783/edge-print-pdf-disable-the-save-as-pdf) | Community answer (snippet) |
| Scanned PDF test (Ctrl+F) and OCR (All tools > Scan & OCR) | See split-pdf-into-invoices / scanned-pdf-wont-split-by-text above | Confirmed |

Left out or NOT confirmed by a vendor page: the **Pages / page range field** in the Windows and Chrome/Edge print dialogs (only third-party guides, e.g. Avery, and Microsoft Q&A snippets; Google's "Print from Chrome" page doesn't mention it); that printing to PDF drops bookmarks and form fields and enlarges files (my general knowledge, hedged in the text with "usually" and "may"); whether Acrobat Standard has Split and Extract; any PDFsam Visual price; Edge 154 "Microsoft Print to PDF" known issue (seen in a snippet only, not used).

## file-server-migration-checklist-office-files (article, checked 2026-12-22)

Steps shared with the Windows Server 2016 article (Get-SmbShare, netdom alias, CNAME failure, DFS root consolidation, PowerPoint Edit Links to Files) and with the rows above are sourced there.

| Claim | Source | Status |
| --- | --- | --- |
| Excel creates relative workbook links whenever possible; they survive only if the workbooks stay in the same location relative to each other; different drives store the absolute path; a source opened over a mapped drive is linked by drive letter | [Microsoft: Description of workbook link management and storage](https://support.microsoft.com/en-us/kb/328440) | Confirmed |
| Office hyperlinks use the UNC path even when they display the mapped drive | [Microsoft: Network mapped drive hyperlinks](https://learn.microsoft.com/troubleshoot/microsoft-365-apps/excel/network-mapped-drive-hyperlinks-unc) | Confirmed |
| Excel: right-click > Edit Link (or Edit Hyperlink); HYPERLINK() formulas are edited in the formula | [Microsoft: Work with links in Excel](https://support.microsoft.com/en-us/Excel/work-with-links-in-excel) | Confirmed |
| Word: right-click a linked object > Linked Object > Links | [Microsoft: Link or embed a PowerPoint slide in Word](https://support.microsoft.com/en-US/PowerPoint/link-or-embed-a-powerpoint-slide-in-a-word-document) | Confirmed |
| Word LINK field holds the source file path, written with double backslashes; Alt+F9 shows the code | [Microsoft: Link field](https://support.microsoft.com/en-us/word/field-codes-link-field) | Confirmed. Editing the path then pressing F9 to repoint is our reading; the page doesn't say it. Try by hand |

Left out, no vendor page found: Word's File > Info > Edit Links to Files and its Change Source button (also used in `content/site.toml` sharepoint-migration-links).

## excel-cant-update-links-after-moving-files (article, checked 2026-12-22)

Error text, Workbook Links, Change source, Edit Links and hidden-link checks also use the rows above.

| Claim | Source | Status |
| --- | --- | --- |
| Refresh all; Break links per source; breaking converts formulas to current values, can't be undone in desktop Excel; Don't Update keeps current data; a source you aren't connected to can't update | [Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links) | Confirmed |
| Edit Links can be restored through Customize the Ribbon; Change Source, Break Link, Check Status (shows OK) | [Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links) | Confirmed |
| Relative vs full path storage; mapped drive links keep the drive letter; https address as an absolute path | [Workbook link management and storage](https://support.microsoft.com/en-us/kb/328440) | Confirmed. "A moved drive letter keeps working if it leads to the same folders" is our reading |
| SharePoint link formula contains the full https address | [Create workbook links](https://support.microsoft.com/en-us/excel/create-workbook-links) | Confirmed (OneDrive example) |
| Excel for the web: Trust workbook links; no refresh across tenants or geographies | [Manage workbook links](https://support.microsoft.com/en-us/excel/manage-workbook-links) | Confirmed |
| Select Data > series > Edit > Series values | [Rename a data series](https://support.microsoft.com/en-us/topic/9b52c40f-b49c-46c9-803e-c38888eb350a) | Confirmed |
| Chart title or text box linked to a cell: type = in the formula bar, select cell, Enter | [Link a chart title, label, or text box](https://support.microsoft.com/en-us/topic/efc8173a-2a8a-423b-b4e2-b10c62fca6f5) | Confirmed for linking. Re-pointing an existing link this way is our reading. Try by hand |
| Name Manager can edit names; Refers to box | [Define and use names](https://support.microsoft.com/en-us/office/use-the-name-manager-in-excel-4d0f13ac-53b7-422e-afd2-abd7ff379c64), [Create workbook links](https://support.microsoft.com/en-us/excel/create-workbook-links) | Confirmed in part. Try by hand |

Not confirmed: desktop Excel's Change source picking a SharePoint file (the vendor page that shows it covers Excel for the web after Google migrations); what path a synced library folder gives; whether Microsoft's migration tools rewrite links (left out).

## name-split-pdf-files-from-invoice-number (article, checked 2026-12-22)

PDFsam Visual, OCR and Print to PDF / Extract pages claims use the rows above.

| Claim | Source | Status |
| --- | --- | --- |
| Reserved characters < > : " / \ \| ? *; no trailing space or period; reserved names CON, PRN, AUX, NUL, COM1, LPT1 (also with an extension); MAX_PATH 260 unless enabled otherwise | [Microsoft: Naming files, paths and namespaces](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file) | Confirmed |
| F2 renames the selected item in File Explorer | [Microsoft: Keyboard shortcuts in Windows](https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec) | Confirmed |
| PDFsam Basic [BOOKMARK_NAME] placeholder, only when splitting by bookmarks | [PDFsam: customize output file names](https://pdfsam.org/customize-file-names/) | Confirmed |

Not tested or left out: the Excel TEXT/concatenation formula (not run in Excel); View > Show > File name extensions (as in the find-external-links article); Tab to move to the next file while renaming; Copy as path.
| PowerShell 5.1: Get-ChildItem -File; Sort-Object by script block; Select-Object @{n;e}; Export-Csv -NoTypeInformation -Encoding UTF8 -NoClobber (overwrites by default) | [Get-ChildItem](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-childitem?view=powershell-5.1), [Sort-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/sort-object?view=powershell-5.1), [Select-Object](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/select-object?view=powershell-5.1), [Export-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/export-csv?view=powershell-5.1) | Confirmed in docs, **script not run** |
| Import-Csv -Encoding UTF8, -Delimiter; Rename-Item -LiteralPath, -NewName, -WhatIf, cannot replace an existing item | [Import-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/import-csv?view=powershell-5.1), [Rename-Item](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/rename-item?view=powershell-5.1) | Confirmed in docs, **script not run** |
| Commands typed or pasted are allowed where script files are not | [about_Execution_Policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies) | Confirmed |
| Excel can save as CSV UTF-8 (Comma delimited) | [Microsoft: Create or edit .csv files](https://support.microsoft.com/en-us/outlook/create-or-edit-csv-files-to-import-into-outlook) | Search summary only |

