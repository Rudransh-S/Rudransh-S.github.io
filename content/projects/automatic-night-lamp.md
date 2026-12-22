{
  "title": "Automatic Night Lamp",
  "organisation": "Guide: Prof. Brejesh Lall",
  "date": "January – April 2025",
  "summary": "An automatic lamp switches on when ambient light falls below an adjustable threshold. A light-dependent resistor senses changes in brightness.",
  "categories": ["Analogue electronics", "Circuit design"],
  "technologies": ["LDR", "LM358", "NPN transistor", "Relay"]
}

## Light sensing and switching

I designed and built a circuit that compares the light sensor signal with a reference set by a potentiometer. An LM358 op-amp acts as the comparator, and an NPN transistor drives the relay.

## Output protection

The relay switches the lamp from the low-power control stage. I added a flyback diode to suppress the voltage spike that occurs when the relay coil turns off.
