from utils import TimeSlicer, Blink
from template import Template

blink = Blink()
template = Template()

time_slicers = [
    TimeSlicer(template.update, 100),
    TimeSlicer(template.but_start.update, 10),
    TimeSlicer(template.but_reset.update, 10),
    TimeSlicer(template.repl_handler.update, 100),
    TimeSlicer(blink.update, 500)
]

while True:
    for slicer in time_slicers:
        slicer.update()