# Terminator 3: Rise of the Machines (Stern, 2003) spatial blockers

Retained VPX SHA-256 `73376fbd167c87f8057b28bf3cd7a3cddb4ec9dc452be7819bde28ffdd44b303`; script `33aaf9c0d4b89d15b57a0295f568f8fcce3381035f0749a9a0cd05981802e8b6`; 1166-file extraction manifest `bd30347a848250c81d6e15a066bdbfd367fe96215beb13ae39b2bb10c533b8d7`; manual `fc11f0a19bd78b83857de36338339fb598386b962f934fe47dfbe1696d5e1a9b`.

Bounds: `left=0 top=0 right=1025 bottom=2325`. Every canonical coordinate is x/1025 and y/2325 rounded to at most six places.

## Placement status

- `validated`: 130 devices
- `observed`: 3 devices
- `candidate`: 0 devices
- controlled `not_applicable` records: 79
- used devices with no placement record: 2

  - `lamp.64-t-x`
  - `lamp.71-terminator-eye`

## Pages

Every measured part agrees with its check within 0.025 of the playfield. The register is `tools/seeds/stern/terminator-3-rise-of-the-machines-2003-register.json`.

- **underside:** Photograph of the underside of a bare playfield, Pinside market ad 89334. 91 controls; leaving each out in turn misses by at most 0.0224.
- **drill:** Service manual, PDF page 123, 'Playfield Terminal Strips, Fuses & Misc.', which shows the drilled board from below, rendered at 300 dpi. 80 controls; leaving each out in turn misses by at most 0.0128.
- **wiring:** Service manual, PDF page 121, the general illumination wiring, the board seen from below. 61 controls; leaving each out in turn misses by at most 0.0184.
- **assemblies:** Service manual, PDF page 121, rendered at 300 dpi, for the assemblies it draws below the board. 63 controls; leaving each out in turn misses by at most 0.0110.
- **switch-map:** Service manual, PDF page 31, switch locations seen from above; the drawing's own image. 69 controls; leaving each out in turn misses by at most 0.0213.
- **coil-map:** Service manual, PDF page 33, coil and flasher locations seen from above; the drawing's own image. 71 controls; leaving each out in turn misses by at most 0.0193.

These parts rest on the manual alone: `t-x-gate`, `right-ramp-switch`, `lockup-1`, `lockup-2`, `lockup-3`, `t-x-vuk`, `kickback`, `dome-26-rear`, `dome-26-front`, `trough-1`, `trough-2`, `trough-3`, `trough-up-kicker`.

## Blockers

- `switch.81-right-flipper-end-of-stroke.sensor`: The G.I. wiring drawing shows the pair of contact points on the flipper assembly below the board, but outside that page's controls. Resolution path: a photograph of an assembled underside whose controls enclose the flippers.
- `switch.83-left-flipper-end-of-stroke.sensor`: The place is the flipper's shaft, not the contact: a text box hides that part of the left assembly on the G.I. wiring drawing. Resolution path: a photograph of an assembled underside whose controls enclose the flippers.
- `gi.relay.emitter.54`, `gi.relay.emitter.55`: The switch location drawing shows the reflector here, but it swivels on its bracket. Resolution path: a Stern drawing or bulletin that gives its aim, or matching photographs of two unaltered machines.
- `gi.relay.emitter.56`, `gi.relay.emitter.57`, `gi.relay.emitter.58`, `gi.relay.emitter.59`, `gi.relay.emitter.60`, `gi.relay.emitter.61`, `gi.relay.emitter.62`, `gi.relay.emitter.63`, `gi.relay.emitter.64`, `gi.relay.emitter.65`: Only the location drawings show the ten bulbs of the back panel's light board. Resolution path: a photograph of the panel, bare or on a machine, that shows the bulbs and the panel's ends.
- `lamp.64-t-x`: No placement is given. The retained table's Lights l64 and l64a show no bulb mesh, so they mark no socket, and the toy primitives LED8 and LED9 beside them belong to its own model of the head. The assembly page shows the bulb in the head, but not where over the board it stands. Resolution path: photographs of the head from two sides that also show the inserts around it.
- `lamp.71-terminator-eye`: No placement is given. The retained table's Light l71 shows no bulb mesh, so it marks no socket, and the toy primitive LED7 beside it belongs to its own model of the head. Photographs show the LED in the head's eye on the viewer's right, but no drawing gives where over the board it stands. Resolution path: photographs of the head from two sides that also show the inserts around it.

## Promotion decision

partial: the observed placements and the two lamps without one keep spatial_placement in coverage.missing.
