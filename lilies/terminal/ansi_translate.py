'''
General thoughts:

Ideally, we should provide some sort of mapping for
all colors to something else, but that's not exactly
possible from a full RGB format.

We want at least 4 different color formats:

full color: Uses direct RGB values, or mappings
            of color names to RGB

256 color:  If RGB value is not found, makes a close
            approximation:
            https://stackoverflow.com/a/26665998

16 color:   It seems like we can have SOME idea of the
            differences between 8 and 16 color if we do
            something like this:
            https://news.ycombinator.com/item?id=4861180

            however, we may want to part this out for
            windows machines that may have different
            functionality. Ideally we use the 256 color
            names throughout, and make a "best guess"
            at whether this terminal should directly
            support 16 color, support 16 color with
            "bright" variant hacks, or other. Make a
            "best effort" here to research and play with
            different terminals to attempt to get the
            best of all worlds.

            Systems that should work like this for color:
            - vt100

            it would appear that legacy xterm terminals
            will bolden the font, which we don't want :(


16 color(pure): SOME terminals (aixterm?) seem to support
            pure 16-color ansi without bold directives.
            We should be using these if possible.
            Windows colors should be considered in this
            range.

8 color:    divide the color space into 8 possible colors
            and attempt to round. This might be easier
            if we use HSL instead of RGB.

We should also have terminal configurations like:
  - supports bold
  - supports underline
  - supports blink
  - etc

Nifty thing:
COLORAMA does not distinguish bright background colors
for windows. It would be nice if we could somehow do this,
although I'm not entirely sure how we communicate that to
colorama at this time. We may need to maintain our own fork.

Terminal database:
https://invisible-island.net/ncurses/terminfo.ti-sections.html
