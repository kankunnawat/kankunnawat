"""The scarf character, traced from Kan's avatar in its own 460px coordinates.

He faces left here, like the avatar. PLACE mirrors him so he walks right,
and puts his feet (y=546, centre x=230) at the origin.
"""
INK = "#16181d"
SKIN = "#f2a183"
SCARF = "#3a57a0"
JACKET = "#2b2f3a"
SEAM = "#6b7385"
PLACE = "scale(-.165 .165) translate(-230 -546)"


def leg(x):
    return (
        f'<path d="M{x} 470 H{x + 80} V515 H{x}Z" fill="#2a3142"/>'
        f'<path d="M{x + 88} 546 H{x - 20} C{x - 30} 520 {x - 8} 506 {x + 14} 502 H{x + 84} C{x + 90} 515 {x + 90} 530 {x + 88} 546Z" fill="#fff"/>'
        f'<path d="M{x - 20} 532 H{x + 86}" fill="none" stroke-width="6"/>'
        f'<path d="M{x + 40} 508 L{x + 28} 526" fill="none" stroke="{SCARF}" stroke-width="9"/>')


CHARACTER = f"""
<g class="legB">{leg(246)}</g><g class="legA">{leg(134)}</g>
<g class="bob">
<path d="M122 370 C84 400 74 446 86 478 C92 494 110 500 132 500 H328 C350 500 368 494 374 478 C386 446 376 400 338 370Z" fill="{JACKET}"/>
<path d="M124 412 C104 440 108 462 142 466 M336 412 C356 440 352 462 318 466 M206 415 V498" fill="none" stroke="{SEAM}" stroke-width="7"/>
<g class="arm"><g class="wave"><path d="M322 452 C348 440 382 392 398 338 L452 354 C440 420 408 474 362 494Z" fill="{JACKET}"/>
<path d="M400 338 C388 322 380 306 388 300 C396 296 404 304 410 312 C404 280 412 258 432 256 C456 254 470 276 468 304 C467 326 460 344 450 354Z" fill="{SKIN}"/><path d="M394 334 L456 353" fill="none" stroke="{SEAM}" stroke-width="7"/></g></g>
<path d="M104 180 H322 V250 C336 238 358 248 356 270 L345 310 H115 C104 290 102 240 104 180Z" fill="{SKIN}"/>
<g class="eyes"><ellipse cx="146" cy="251" rx="29" ry="40" fill="#fff"/><ellipse cx="247" cy="251" rx="31" ry="40" fill="#fff"/>
<path d="M118 238 A29 40 0 0 1 174 238Z M217 238 A31 40 0 0 1 277 238Z" fill="{SKIN}"/>
<ellipse cx="143" cy="258" rx="8" ry="17" fill="{INK}" stroke="none"/><ellipse cx="243" cy="258" rx="9" ry="17" fill="{INK}" stroke="none"/></g>
<path d="M104 194 C94 188 88 178 90 166 L85 168 C88 156 93 149 99 143 L89 138 C105 98 160 72 225 72 C275 72 310 82 331 104 L326 92 C337 97 341 106 342 114 L359 101 C357 110 355 116 352 120 L369 122 C363 127 359 129 354 131 C378 160 384 195 380 225 C378 240 372 250 364 258 C352 244 336 244 328 256 C316 240 318 222 311 206 C300 195 298 180 295 166 C280 182 255 192 232 192 C242 184 248 178 250 170 C225 188 190 197 165 195 C178 186 186 176 191 164 C165 182 130 190 104 194Z" fill="{INK}"/>
<g class="shades"><path d="M102 212 H345" fill="none" stroke-width="12"/><path d="M106 208 H188 L183 270 C176 298 118 298 111 270Z M204 208 H292 L286 270 C279 298 217 298 210 270Z" fill="{INK}"/><path d="M128 230 L148 258 M230 230 L250 258" fill="none" stroke="#fff" stroke-width="8"/></g>
<path d="M100 238 C58 240 52 280 72 305 C48 335 60 365 90 385 C140 416 200 418 245 416 H325 C378 400 405 365 394 320 C416 285 405 240 372 236 C384 258 365 280 330 290 C270 305 180 308 130 290 C105 280 90 262 100 238Z" fill="{SCARF}"/>
<path d="M72 305 C110 342 170 358 236 360 M152 378 C180 386 210 388 236 386 M340 346 C362 338 382 326 394 312" fill="none" stroke-width="7"/>
<g class="tail"><path d="M243 298 C245 280 275 275 290 284 C305 270 330 275 335 295 C345 340 340 370 352 410 C358 432 342 440 322 436 C300 452 262 454 240 446 C226 440 236 420 244 400 C258 365 260 330 243 298Z" fill="{SCARF}"/><path d="M290 284 C303 300 305 330 301 362" fill="none" stroke-width="7"/></g>
</g>
"""

# The feet kick apart in the air. He sways gently the whole time.
STYLE = """
.legA{--kick:-26px;--turn:12deg;transform-origin:174px 480px}
.legB{--kick:26px;--turn:-12deg;transform-origin:286px 480px}
.bob{transform-origin:230px 500px;animation:bob 1s ease-in-out infinite alternate}
@keyframes bob{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
.tail{transform-origin:290px 290px;animation:tail .5s ease-in-out infinite alternate}
@keyframes tail{from{transform:rotate(-2deg)}to{transform:rotate(-15deg)}}
.arm,.wave{transform-origin:350px 460px}
.wave{animation:wave .45s ease-in-out infinite alternate}
@keyframes wave{from{transform:rotate(18deg)}to{transform:rotate(46deg)}}
.eyes{transform-origin:196px 255px;animation:blink 4s infinite}
"""
