// Side-pushed (right-angle) through-hole reset button with a metal bracket,
// like the Yushakobo "タクタイルスイッチ 3x6x4.3mm ブラケット付き".
//
// The button's plunger points toward the board edge (drawn as a small box on
// the front of the outline), so place this footprint right at the edge.
//
// !! The hole positions are typical values for this kind of switch, NOT taken
// from a datasheet. Measure your own switch and change the numbers below.
//
// Params (all in mm):
//   pin_pitch:      distance between the 2 signal pins          (default 4.5)
//   pin_y:          how far behind the front face the pins are  (default 2.0)
//   bracket_pitch:  distance between the 2 bracket legs         (default 7.0)
//   bracket_y:      how far behind the front face the legs are  (default 1.6)
//   pin_drill / bracket_drill: hole sizes                       (1.0 / 1.3)
//   from / to:      the two nets the button connects            (GND / RST)
module.exports = {
  params: {
    designator: 'RST',
    side: 'F',
    pin_pitch: 4.5,
    pin_y: 2.0,
    bracket_pitch: 7.0,
    bracket_y: 1.6,
    pin_drill: 1.0,
    bracket_drill: 1.3,
    from: { type: 'net', value: 'GND' },
    to: { type: 'net', value: 'RST' },
  },
  body: p => {
    const px = p.pin_pitch / 2
    const bx = p.bracket_pitch / 2
    const silk = (layer) => `
    (fp_line (start -3 0) (end 3 0) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start 3 0) (end 3 3.5) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start 3 3.5) (end -3 3.5) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start -3 3.5) (end -3 0) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start -1.2 0) (end -1.2 -1.2) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start -1.2 -1.2) (end 1.2 -1.2) (layer "${layer}") (stroke (width 0.15) (type solid)))
    (fp_line (start 1.2 -1.2) (end 1.2 0) (layer "${layer}") (stroke (width 0.15) (type solid)))`
    return `
  (footprint "banana:reset_switch_tht_side"
    (layer "${p.side}.Cu")
    ${p.at}
    (property "Reference" "${p.ref}"
      (at 0 5 ${p.r})
      (layer "${p.side}.SilkS")
      ${p.ref_hide}
      (effects (font (size 1 1) (thickness 0.15)))
    )
    (fp_text user "RST" (at 0 1.75 ${p.r}) (layer "F.SilkS") (effects (font (size 0.8 0.8) (thickness 0.12))))
    (fp_text user "RST" (at 0 1.75 ${p.r}) (layer "B.SilkS") (effects (font (size 0.8 0.8) (thickness 0.12)) (justify mirror)))
    ${silk('F.SilkS')}
    ${silk('B.SilkS')}
    (pad "1" thru_hole circle (at ${-px} ${p.pin_y} ${p.r}) (size ${p.pin_drill + 0.7} ${p.pin_drill + 0.7}) (drill ${p.pin_drill}) (layers "*.Cu" "*.Mask") ${p.from.str})
    (pad "2" thru_hole circle (at ${px} ${p.pin_y} ${p.r}) (size ${p.pin_drill + 0.7} ${p.pin_drill + 0.7}) (drill ${p.pin_drill}) (layers "*.Cu" "*.Mask") ${p.to.str})
    (pad "" thru_hole circle (at ${-bx} ${p.bracket_y} ${p.r}) (size ${p.bracket_drill + 0.7} ${p.bracket_drill + 0.7}) (drill ${p.bracket_drill}) (layers "*.Cu" "*.Mask"))
    (pad "" thru_hole circle (at ${bx} ${p.bracket_y} ${p.r}) (size ${p.bracket_drill + 0.7} ${p.bracket_drill + 0.7}) (drill ${p.bracket_drill}) (layers "*.Cu" "*.Mask"))
  )
`
  }
}
