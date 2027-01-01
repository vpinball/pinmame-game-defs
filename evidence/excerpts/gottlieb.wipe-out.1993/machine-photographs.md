# What photographs and topics about real Wipe Out machines show

Source: pictures and forum topics from Pinside, acquired on 2027-01-01 and retained under
`review-artifacts/gottlieb.wipe-out.1993/machine-photographs-2027-01-01/` with their pages in `README.md`, the two readers'
pixel reads in `reads.json`, and a manifest (SHA-256 `70301c1d9b94474e91da1467a2eb75564041a7dffacbe03831458976ff8b7034`).

**Complete playfields** (`top-a1`, `top-a2`, `top-b1`, `top-b2`, `top-c`, `top-d`, `top-e`, `top-f`, `top-g`, `top-k`): ten
pictures of eight machines. They show the slalom with six bulb covers and six lane slots, the apron with its six SKIERS LEDs,
the flash domes on the mountain, over the drop targets, over the BOWL targets and over the upkicker, the pop bumpers and the
four BOWL targets. `tools/wipe_out_register.py` measures them.

**Undersides** (`underside-a.jpeg`, market ad 179076; `underside-f.jpg`, gallery picture 1888876): two machines, both wired.
White labels name the switches with the numbers of the ROM's Switch Matrix Test, A and B for 100 and 110. On machine A both
readers read SW 24, SW 34, SW 25, SW A3, SW B2, SW B3, SW 12, SW 14 and SW 15; on machine F SW A3, SW 14, SW 15, SW 95 and
SW 93. At the outlane and return-lane slots stand small boards printed SMART SWITCH. Machine A's underside also shows a
microswitch tagged SW34, another tagged SW35, a switch block at SW 24, and coils at the trough and the outhole, printed
A-26451 where the print can be read. The harness covers
most G.I. sockets, and neither picture shows the rear squarely.

**Ski lift** (`ramp-a.jpeg`, machine of ad 179076): the belt between the two mountains at the left.

**Starting gate** (`gate-above.png`, `gate-front.png`, post 8165389): two balls wait at the top of the slalom behind a pin
that stands up in the middle of the lane.

**Smart switch** (`topic-gottlieb-smart-switch-question-on-wipe-out.html`, posts 1 and 4):

> I have Wipe Out with smart switch SWA4 not working. This is a roll over that starts the ski lift for multiball. (...) part
> 28625.

> the smart switches are an optical piezo strip that if bent give a signal to the matrix. they cant be cleaned, (...) normal
> leaf switches can be used but i have found the fast hits sometimes dont register

**Ski lift motor** (`topic-wipe-out-ski-lift-motor-not-working.html`, posts 1 and 2), by an owner with the manual at hand:

> The B relay pulls in in Test mode. (...) The circuit appears to be quite simple, 50VAC to the motor broken by the B relay.

> ski lift working again, it was just the contacts on the switch on the B relay needing a good clean.

The owner adds that the schematic draws a part VR1, taken for a varistor, across the relay's contacts.

**Starting gate opto** (`topic-wipe-out-gate-release-issues.html`, posts 1, 3 and 4):

> When doing Avalanche and Multiball feature it just holds a ball at the top and wont release it until it goes searching for
> the lost ball. Also when the game is finished the release pin will just go up and down on its own

> During the switch test it was registering as on when it shouldn't.

> the issue was the OPTO LEDs. I replaced them both and it eventually resolved the issue.
