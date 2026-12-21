+++
title = "Windows Server 2016 support ends: check your Office links"
description = "Windows Server 2016 support ends in January 2027. Before you move its file shares, find the Excel, Word and PowerPoint links that point at the old server name."
date = 2026-12-21
product = "link-migrator"
toolbox = "short"
+++

Windows Server 2016 reaches the end of its extended support in January 2027, and a file server that
still runs it is one of the things you now have to move, upgrade or pay to keep patched. If you
move its shares to a new server, the Office files that point at the old name stop working: Excel
workbooks warn that *"We can't update some of the links in your workbook right now"*, Word documents
wait on a template that is no longer there, and hyperlinks open an error.

This guide is for an IT admin or MSP technician with a move planned in the next few weeks. It covers
the date and what comes after it, how to check what a server runs, which Office links break and how
to list them before the move, and how to keep the old name working for a while. It uses nothing but
Windows, PowerShell and Office.

## The date, and what comes after it

Microsoft's lifecycle page for Windows Server 2016 lists the end of extended support as 13 January
2027 06:59:59 and says its dates are Pacific time, while Microsoft's other pages and most notices say
12 January, so plan for 12 January as the last day. After that date Windows Server 2016 gets no more
security updates, unless the server is enrolled in Extended Security Updates (ESU).

ESU is paid. Microsoft documents one route for servers outside Azure: enrolling them through
Azure Arc. The Azure Arc page says ESUs for Windows Server 2016 give Critical and Important security
updates for up to three years, through 2030, that they can be configured in the Azure portal from 3
August 2026, and that billing begins on 13 January 2027. It also lists requirements: the Azure
Connected Machine agent (version 1.62 or higher), the Standard or Datacenter edition, and Software
Assurance, or SPLA or Server Subscription licensing. The lifecycle page lists the same three ESU
years (the first runs from 13 January 2027 to 11 January 2028).
([Microsoft: Prepare to deliver ESUs through Azure Arc](https://learn.microsoft.com/en-us/azure/azure-arc/servers/prepare-extended-security-updates),
[Microsoft: Windows Server 2016 lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2016))

ESU buys time for the server. It does not stop the links in your Office files from pointing at it,
and a move you postpone is still a move.

## Step 1: Check what each server runs

On the server, open PowerShell and run:

```powershell
Get-ComputerInfo -Property "*version"
```

The `OsVersion` line shows the build. Windows Server 2016 is OS build **14393**; Microsoft's
release information page lists it as "Windows Server 2016 (version 1607)". Or run `systeminfo` in a
command prompt, which prints the operating system configuration; `systeminfo /s <computer>` asks a
remote computer.
([Get-ComputerInfo](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-computerinfo),
[systeminfo](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/systeminfo),
[Windows Server release information](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info))

Do this for every server that holds shares, not only the one you already know about. Servers that
were set up years ago and forgotten are the ones that surprise you in January.

## Why the move breaks Office files

Office stores the **location** of anything it links to, not just the file name:

- **Excel workbook links** store the full path of the source workbook, such as
  `\\oldsrv\finance\[Rates.xlsx]Rates`. When the path no longer exists, Excel can't refresh the
  values and shows the warning each time the workbook opens, with an **Update** or **Don't Update**
  choice.
- **Hyperlinks** to files on a share store that file's path, and clicking one after the move opens an
  error.
- **Linked objects and pictures** in Word, Excel and PowerPoint (a chart pasted from Excel as a link,
  for example) keep a path to their source file.
- **Word templates**: many documents remember the template they were created from as a full network
  path. When that server is gone, Word waits for the network to time out on every open ("Contacting
  *server*", press <kbd>Esc</kbd>), so the documents open slowly rather than fail.

The files themselves are fine after the move. Only the addresses inside them are wrong.

## Step 2: List what uses each share before the move

You want two lists: which **shares** and **clients** use the old server, and which **files** point at it.

### Shares and clients

On the old server:

1. `Get-SmbShare` lists the shares and their paths.
2. `Get-SmbSession | Select-Object ClientComputerName, ClientUserName, NumOpens, SecondsIdle` lists
   the clients that are connected right now.
3. `Get-SmbSession` only shows **current** sessions. A script or a person who connects once a month
   isn't in the list. To catch them, turn on the **Audit File Share** audit policy and read event
   5140 ("A network share object was accessed") in the Security log for a few weeks. Microsoft says
   the events record the source (IP address and port) and the user account. The setting audits
   every share on the server, so expect a busy log.

([Get-SmbSession](https://learn.microsoft.com/en-us/powershell/module/smbshare/get-smbsession),
[Get-SmbShare](https://learn.microsoft.com/en-us/powershell/module/smbshare/get-smbshare),
[Audit File Share](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/audit-file-share))

This tells you **who** connects. It doesn't tell you which files contain links, which is the next list.

### Files that point at the old server

Work on copies of the files, and search for the old server's name instead of a file type.

- **Excel workbooks:** the method in
  [How to find every external link in an Excel workbook](/blog/find-external-links-excel/) covers
  cell formulas, defined names, shapes, chart titles and chart series. Use your server's name
  (`oldsrv`) in the **Find what** box in place of `.xl`. In short: Workbook Links pane first, then
  <kbd>Ctrl</kbd>+<kbd>F</kbd> with **Within: Workbook** and **Look in: Formulas**, then Name Manager.
  Microsoft's own help says there is no automatic way to find every link in a workbook.
- **Excel hyperlinks:** Find doesn't search hyperlink addresses. Right-click each hyperlink and
  choose **Edit Hyperlink** to read the address.
- **Word hyperlinks:** press <kbd>Alt</kbd>+<kbd>F9</kbd> to show the field codes, then search for
  the old server name in the `HYPERLINK` fields.
- **Word templates:** open the document, go to **File > Options > Add-ins**, set **Manage** to
  **Templates** and click **Go**. The path shown is the attached template.
- **PowerPoint linked pictures and objects:** go to **File > Info**, and under **Related Documents**
  click **Edit Links to Files**. The list shows each source path. (If you don't see Related
  Documents, save the presentation first.)

Write the results down per file. They become the checklist for the testing step at the end.

## Step 3: Keep the old name working for a while

If the new server takes over the old server's name, nothing inside the Office files needs to change
the day you move. That gives you time to repoint the links properly. There are two documented ways
to do it, and both have limits.

### A DNS alias (CNAME) on its own is not enough for file shares

Pointing the old name at the new server with a DNS CNAME record looks like the obvious fix. For SMB
file shares Microsoft documents that it fails: clients running Windows 10, Windows 11, Windows
Server 2016 or later can't open `\\CNAME\share_name` and get errors such as *"Logon Failure: The
target account name is incorrect"* or *"You might not have permission to use this network
resource"*, while the server's real name still works. Microsoft gives the cause as a missing service
principal name (SPN) for the alias, and says to avoid a DNS CNAME for the file server's alternative
name.
([Microsoft: SMB file server share access is unsuccessful through DNS CNAME alias](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/dns-cname-alias-cannot-access-smb-file-server-share))

### A computer name alias with netdom

Microsoft's recommended fix is to define the alias on the file server's computer account instead, in
an elevated PowerShell or command prompt window:

```
Netdom computername <ComputerOriginalName> /add:<Alias>
```

The TechNet-era Microsoft blog post on this says the command registers the DNS A record and the
extra SPNs, and that you can check the result with `netdom computername <name> /enum` and
`setspn -l <name>`. Its limits:

- It needs a connection to a domain controller, and the user needs write permission to the
  `msDS-AdditionalDnsHostName` attribute on the computer object in Active Directory.
- If the alias name already belongs to another machine the command fails, so the old server's name
  has to be freed first (the old server renamed or removed from the domain).

([Microsoft Tech Community: Using computer name aliases in place of DNS CNAME records](https://techcommunity.microsoft.com/blog/coreinfrastructureandsecurityblog/using-computer-name-aliases-in-place-of-dns-cname-records/259064))

### A DFS namespace with root consolidation

DFS Namespaces gives you a layer between the path users type and the server that holds the data: a
folder in the namespace points at one or more *folder targets* (the UNC paths of the real shares),
and clients are redirected to them.
([Microsoft: DFS Namespaces overview](https://learn.microsoft.com/en-us/windows-server/storage/dfs-namespaces/dfs-overview))

To keep an **old server name** working, Microsoft documents *root consolidation*, in its guide for
moving to Azure Files, where one DFS Namespaces server answers to several old file server names. The
requirements and limits from that page:

- Root consolidation works only with **stand-alone** namespaces, and the namespace must not be hosted
  on a domain controller.
- You need an Active Directory domain, a domain-joined member server with the DFS Namespaces role,
  and Domain Administrator rights or delegated write access to `servicePrincipalName`.
- The old name is pointed at the DFS server with a DNS alias (CNAME), and the feature is switched on
  with a registry value (`ServerConsolidationRetry` under
  `HKLM:SYSTEM\CurrentControlSet\Services\Dfs\Parameters\Replicated`) and a restart of the `Dfs`
  service.
- A stand-alone namespace can't have several namespace servers for redundancy. Use a failover
  cluster for that.
- Taking over a server name is "a cutover, not an additive change": the old server goes offline
  during the changeover.
- Print queues, DFS Replication members, scheduled tasks, backup jobs and scripts that use the old
  name **stop working**.

([Microsoft: How to use DFS Namespaces with Azure Files](https://learn.microsoft.com/azure/storage/files/files-manage-namespaces))

!!! warning "An alias is a bridge, not a fix"
    Both approaches leave every Office file pointing at a name that now belongs to something else.
    Keep a record of which servers are aliased, and plan to repoint the links, or the next move
    brings the same problem back.

## Step 4: Repoint the links once the new server is live

When you're ready to stop depending on the old name, change the source in each file:

- **Excel:** **Data > Queries and Connections > Workbook Links**, then **More Commands (...) >
  Change source** next to the old source, and pick the file in its new location. This repoints every
  formula, defined name and chart series that uses it. Older versions have **Data > Edit Links**
  in the same place.
- **Excel hyperlinks:** **Edit Hyperlink**, one at a time.
- **Word hyperlinks:** with field codes showing (<kbd>Alt</kbd>+<kbd>F9</kbd>), use **Find and
  Replace** to change the old server name inside the `HYPERLINK` fields, then press
  <kbd>Ctrl</kbd>+<kbd>A</kbd> and <kbd>F9</kbd> to update the fields (without this the links keep
  pointing at the old place), and <kbd>Alt</kbd>+<kbd>F9</kbd> to hide the codes.
- **Word templates:** **File > Options > Add-ins > Manage: Templates > Go**, then **Attach** and
  choose the template in its new location, or Normal.dotm.
- **PowerPoint:** **File > Info > Edit Links to Files**, select the link, **Change Source**, go to the
  new location and click **Open**, then **Update now**.

([Microsoft: Manage workbook links](https://support.microsoft.com/en-us/office/find-links-external-references-in-a-workbook-fcbf4576-3aab-4029-ba25-54313a532ff1),
[Microsoft: Update or remove a broken link to an external file](https://support.microsoft.com/en-us/powerpoint/update-or-remove-a-broken-link-to-an-external-file))

## Step 5: What to test afterwards

Test from a client PC that has never been to the new server, signed in as an ordinary user:

1. Open the path the old way (`\\oldsrv\share`), by name and by the short and full DNS names. If you
   used an alias, this is the test that catches the SPN problem above.
2. Open a sample of workbooks that link to other workbooks. Check that the **Update** prompt
   succeeds, that the values match the old ones, and that **Workbook Links** shows no broken
   sources.
3. Open a Word document that used an attached template and check that it opens at normal speed.
4. Click hyperlinks in Excel, Word and PowerPoint that point at the share.
5. Open presentations with linked charts or pictures, and check **Edit Links to Files**.
6. Check what isn't an Office file: mapped drive scripts, scheduled tasks, backup jobs and print
   queues that used the old name.
7. Check the SMB sessions and the audit log on the old server again after a week. Anything still
   connecting to it is something you missed.

## Where the manual method stops working

Every step above is for **one file at a time**, and some are per sheet, per chart or per link:

- Excel objects are found one sheet at a time, and every chart title and series is clicked.
- Hyperlinks are read and edited individually in Excel and PowerPoint.
- Each Word document's template and fields are checked in that document.
- Microsoft's own help says there is no automatic way to find all the links in a workbook, and
  nothing lists them across a folder.

For a team share with a few dozen files, that's an afternoon. For a department with thousands of
workbooks, documents and presentations, it's weeks, and the files you miss show up as warnings and
stale numbers after the move. At that scale people use a script or a tool that reads the files
directly, the same idea as looking inside the file's ZIP structure, across a whole folder.

## Summary

| Job | How |
| --- | --- |
| End date | 12 January 2027 (the lifecycle page's table shows 13 January 06:59:59); ESU through Azure Arc is paid |
| What a server runs | `Get-ComputerInfo -Property "*version"` (build 14393 = Windows Server 2016) or `systeminfo` |
| Shares and clients | `Get-SmbShare`, `Get-SmbSession`, Audit File Share (event 5140) |
| Links to the old server | Workbook Links, <kbd>Ctrl</kbd>+<kbd>F</kbd>, Name Manager, <kbd>Alt</kbd>+<kbd>F9</kbd>, Edit Links to Files |
| Keep the old name | `netdom computername ... /add:` alias, or DFS root consolidation; not a plain CNAME |
| Repoint | Change source, Edit Hyperlink, Attach template, Find and Replace in fields |
| Test | Old path, linked workbooks, templates, hyperlinks, linked objects, old server's sessions |
