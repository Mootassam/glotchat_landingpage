"""GlotChat website generator.

    python src/build.py            build every page in every language
    python src/build.py --no-og    skip the social preview images (faster while editing)

Text lives in src/content/<lang>.yaml (English first: en.yaml is the reference every other
language is checked against). Layout lives in src/templates/. Site settings in src/config.py.
The output is plain static HTML in the repository root, which Vercel serves as-is.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html as _html
import json
import os
import re
import shutil
import subprocess
import sys

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined, pass_context  # noqa: F401
from markupsafe import Markup

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import config as cfg  # noqa: E402

MANIFEST = os.path.join(ROOT, ".generated.json")
MEDIA_V = ""                 # set by build(): changes when any demo clip changes
MEDIA_DATE = "2026-10-27"          # when the demo clips were last recorded (VideoObject uploadDate)
ICON_TG = ('<svg class="tgi" viewBox="0 0 24 24" aria-hidden="true"><path d="M21.9 4.3 18.6 19.8c-.2 1.1-.9 1.4-1.8.9l-5-3.7-2.4 '
           '2.3c-.3.3-.5.5-1 .5l.4-5.1 9.3-8.4c.4-.4-.1-.6-.6-.2L5.9 13.3l-5-1.6c-1.1-.3-1.1-1.1.2-1.6L20.6 2.6c.9-.3 1.7.2 1.3 1.7z"/></svg>')
DLI = ('<svg class="dli" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 '
       '2-2v-2" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
# the AI engines' official marks (Simple Icons, CC0) in their brand colours, for the engines strip (2026-12)
BRAND = {
    "deepseek": '<svg aria-hidden="true" viewBox="0 0 24 24"><path fill="#5786FE" d="M23.748 4.651c-.254-.124-.364.113-.512.233-.051.04-.094.09-.137.137-.372.397-.806.657-1.373.626-.829-.046-1.537.214-2.163.848-.133-.782-.575-1.248-1.247-1.548-.352-.155-.708-.311-.955-.65-.172-.24-.219-.509-.305-.774-.055-.16-.11-.323-.293-.35-.2-.031-.278.136-.356.276-.313.572-.434 1.202-.422 1.84.027 1.436.633 2.58 1.838 3.393.137.094.172.187.129.323-.082.28-.18.553-.266.833-.055.179-.137.218-.328.14a5.5 5.5 0 0 1-1.737-1.179c-.857-.828-1.631-1.743-2.597-2.46a12 12 0 0 0-.689-.47c-.985-.957.13-1.743.387-1.836.27-.098.094-.433-.778-.428-.872.003-1.67.295-2.687.685a3 3 0 0 1-.465.136 9.6 9.6 0 0 0-2.883-.101c-1.885.21-3.39 1.1-4.497 2.622C.082 8.776-.231 10.854.152 13.02c.403 2.284 1.568 4.175 3.36 5.653 1.857 1.533 3.997 2.284 6.438 2.14 1.482-.085 3.132-.284 4.994-1.86.47.234.962.328 1.78.398.629.058 1.235-.031 1.705-.129.735-.155.684-.836.418-.961-2.155-1.004-1.682-.595-2.112-.926 1.095-1.295 2.768-3.598 3.284-6.733.05-.346.115-.834.108-1.114-.004-.171.035-.238.23-.257a4.2 4.2 0 0 0 1.545-.475c1.397-.763 1.96-2.016 2.093-3.517.02-.23-.004-.467-.247-.588M11.58 18.168c-2.088-1.642-3.101-2.183-3.52-2.16-.39.024-.32.472-.234.763.09.288.207.487.371.74.114.167.192.416-.113.603-.673.416-1.842-.14-1.897-.168-1.361-.801-2.5-1.86-3.301-3.306-.775-1.393-1.225-2.888-1.299-4.482-.02-.385.094-.522.477-.592a4.7 4.7 0 0 1 1.53-.038c2.131.311 3.946 1.264 5.467 2.774.868.86 1.525 1.887 2.202 2.89.72 1.066 1.494 2.082 2.48 2.915.348.291.626.513.892.677-.802.09-2.14.109-3.055-.615zm1.001-6.44a.306.306 0 0 1 .415-.287.3.3 0 0 1 .113.074.3.3 0 0 1 .086.214c0 .17-.136.307-.308.307a.303.303 0 0 1-.306-.307m3.11 1.596c-.2.081-.4.151-.591.16a1.25 1.25 0 0 1-.798-.254c-.274-.23-.47-.358-.551-.758a1.7 1.7 0 0 1 .015-.588c.07-.327-.007-.537-.238-.727-.188-.156-.426-.199-.689-.199a.6.6 0 0 1-.254-.078.253.253 0 0 1-.114-.358 1 1 0 0 1 .192-.21c.356-.202.767-.136 1.146.016.352.144.618.408 1.001.782.392.451.462.576.685.915.176.264.336.536.446.848.066.194-.02.353-.25.45"/></svg>',
    "claude": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#D97757" d="m4.7144 15.9555 4.7174-2.6471.079-.2307-.079-.1275h-.2307l-.7893-.0486-2.6956-.0729-2.3375-.0971-2.2646-.1214-.5707-.1215-.5343-.7042.0546-.3522.4797-.3218.686.0608 1.5179.1032 2.2767.1578 1.6514.0972 2.4468.255h.3886l.0546-.1579-.1336-.0971-.1032-.0972L6.973 9.8356l-2.55-1.6879-1.3356-.9714-.7225-.4918-.3643-.4614-.1578-1.0078.6557-.7225.8803.0607.2246.0607.8925.686 1.9064 1.4754 2.4893 1.8336.3643.3035.1457-.1032.0182-.0728-.164-.2733-1.3539-2.4467-1.445-2.4893-.6435-1.032-.17-.6194c-.0607-.255-.1032-.4674-.1032-.7285L6.287.1335 6.6997 0l.9957.1336.419.3642.6192 1.4147 1.0018 2.2282 1.5543 3.0296.4553.8985.2429.8318.091.255h.1579v-.1457l.1275-1.706.2368-2.0947.2307-2.6957.0789-.7589.3764-.9107.7468-.4918.5828.2793.4797.686-.0668.4433-.2853 1.8517-.5586 2.9021-.3643 1.9429h.2125l.2429-.2429.9835-1.3053 1.6514-2.0643.7286-.8196.85-.9046.5464-.4311h1.0321l.759 1.1293-.34 1.1657-1.0625 1.3478-.8804 1.1414-1.2628 1.7-.7893 1.36.0729.1093.1882-.0183 2.8535-.607 1.5421-.2794 1.8396-.3157.8318.3886.091.3946-.3278.8075-1.967.4857-2.3072.4614-3.4364.8136-.0425.0304.0486.0607 1.5482.1457.6618.0364h1.621l3.0175.2247.7892.522.4736.6376-.079.4857-1.2142.6193-1.6393-.3886-3.825-.9107-1.3113-.3279h-.1822v.1093l1.0929 1.0686 2.0035 1.8092 2.5075 2.3314.1275.5768-.3218.4554-.34-.0486-2.2039-1.6575-.85-.7468-1.9246-1.621h-.1275v.17l.4432.6496 2.3436 3.5214.1214 1.0807-.17.3521-.6071.2125-.6679-.1214-1.3721-1.9246L14.38 17.959l-1.1414-1.9428-.1397.079-.674 7.2552-.3156.3703-.7286.2793-.6071-.4614-.3218-.7468.3218-1.4753.3886-1.9246.3157-1.53.2853-1.9004.17-.6314-.0121-.0425-.1397.0182-1.4328 1.9672-2.1796 2.9446-1.7243 1.8456-.4128.164-.7164-.3704.0667-.6618.4008-.5889 2.386-3.0357 1.4389-1.882.929-1.0868-.0062-.1579h-.0546l-6.3385 4.1164-1.1293.1457-.4857-.4554.0608-.7467.2307-.2429 1.9064-1.3114Z"/></svg>',
    "openai": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#000000" d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/></svg>',
    "qwen": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#6950EF" d="M23.919 14.545 20.817 9.17l1.47-2.544a.56.56 0 0 0 0-.566l-1.633-2.83a.57.57 0 0 0-.49-.283h-6.207L12.487.402a.57.57 0 0 0-.49-.284H8.732a.56.56 0 0 0-.49.284L5.139 5.775h-2.94a.56.56 0 0 0-.49.284L.077 8.887a.56.56 0 0 0 0 .567L3.18 14.83l-1.47 2.545a.56.56 0 0 0 0 .566l1.634 2.83a.57.57 0 0 0 .49.283h6.205l1.47 2.545a.57.57 0 0 0 .49.284h3.266a.57.57 0 0 0 .49-.284l3.104-5.375h2.94a.57.57 0 0 0 .49-.283l1.634-2.828a.55.55 0 0 0-.004-.568M8.733.686l1.634 2.828-1.634 2.828H21.8L20.164 9.17H7.425L5.63 6.06Zm1.306 19.801-6.205-.002 1.634-2.83h3.265L2.201 6.344h3.267q3.182 5.517 6.367 11.032zm10.124-5.66L18.53 12l-6.532 11.315-1.634-2.83c2.129-3.673 4.25-7.351 6.373-11.028h3.592l3.102 5.374z"/></svg>',
    "deepl": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0F2B46" d="M20.907 4.93953 12.68543.18573a1.3577 1.3577 0 0 0-1.3709 0L3.09298 4.9565a1.3766 1.3766 0 0 0-.68639 1.18233v9.52646a1.3766 1.3766 0 0 0 .68639 1.19363l8.22157 4.75946.06223.03583 4.04856 2.3458-.01131-2.06106.0075-1.1446.0038.01885v-.38467c0-.23006.1188-.43371.29605-.56005l.264-.15086.12633-.06977h-.0075l4.80283-2.7795a1.3803 1.3803 0 0 0 .68639-1.19551V6.13505a1.3803 1.3803 0 0 0-.68642-1.19552m-9.85269 9.68863a1.4275 1.4275 0 0 1-.39976 1.3841 1.4086 1.4086 0 0 1-1.97054 0 1.4199 1.4199 0 0 1 0-2.06294 1.4086 1.4086 0 0 1 2.0422.07543l3.32822-1.91585.6864.38656zm5.77019-2.41367a1.4086 1.4086 0 0 1-1.97054 0 1.4256 1.4256 0 0 1-.3696-1.47837l-.0132.0075-3.7525-2.1723-.05657.05656a1.4086 1.4086 0 0 1-1.97053 0 1.4199 1.4199 0 0 1 0-2.06293 1.4086 1.4086 0 0 1 1.97242 0c.3941.37713.52422.91832.39033 1.40672l3.7808 2.20059.01886-.01886a1.4086 1.4086 0 0 1 1.97242 0 1.42746 1.42746 0 0 1 0 2.06105z"/></svg>',
    "gemini": '<svg viewBox="0 0 24 24" aria-hidden="true"><defs><linearGradient id="gmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4285F4"/><stop offset="1" stop-color="#9B72CB"/></linearGradient></defs><path fill="url(#gmg)" d="M12 1c.6 5.6 4.4 9.4 10 10v2c-5.6.6-9.4 4.4-10 10h-.1c-.6-5.6-4.4-9.4-10-10v-2c5.6-.6 9.4-4.4 10-10z"/></svg>',
    "pc": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zM8 21h8M12 17v4"/></svg>',
}
# the chat apps' marks (simple glyphs drawn here, not the companies' logo files)
ICONS = {
    "dl": DLI,
    "wa": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.2a9.7 9.7 0 0 0-8.4 14.6L2.3 21.7l5-1.3A9.7 9.7 0 1 0 12 2.2zm0 17.7c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1 1 12 19.9zm4.4-6c-.2-.1-1.4-.7-1.7-.8-.2-.1-.4-.1-.5.1l-.8 1c-.1.2-.3.2-.5.1a6.6 6.6 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 4.9 4.9 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6.5-.1 1.4-.6 1.6-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>',
    "tg": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M21.9 4.3 18.6 19.8c-.2 1.1-.9 1.4-1.8.9l-5-3.7-2.4 2.3c-.3.3-.5.5-1 .5l.4-5.1 9.3-8.4c.4-.4-.1-.6-.6-.2L5.9 13.3l-5-1.6c-1.1-.3-1.1-1.1.2-1.6L20.6 2.6c.9-.3 1.7.2 1.3 1.7z"/></svg>',
    "ms": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5" fill="var(--fbf,none)"/><path fill="currentColor" transform="translate(1.5 1.5) scale(.875)" d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>',
    "ig": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M7.5 3h9A4.5 4.5 0 0 1 21 7.5v9a4.5 4.5 0 0 1-4.5 4.5h-9A4.5 4.5 0 0 1 3 16.5v-9A4.5 4.5 0 0 1 7.5 3z"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>',
    "bd": '<img class="ai" src="/assets/img/app-band.png" width="18" height="18" alt="">',
    "tt": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M16.6 2h-3.4v13.3a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9a6.3 6.3 0 1 0 5.4 6.3V8.6a8 8 0 0 0 4.4 1.3V6.5a4.5 4.5 0 0 1-4.4-4.5z"/></svg>',
    "th": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M15.9 11.1c-.1 0-.2-.1-.3-.1-.2-3-1.8-4.7-4.6-4.7-1.6 0-3 .7-3.8 2l1.5 1c.6-.9 1.6-1.1 2.3-1.1 1 0 1.7.3 2.1.8.3.4.5.9.6 1.6-.8-.1-1.7-.2-2.6-.1-2.6.1-4.2 1.7-4.1 3.8.1 1.1.6 2 1.5 2.6.8.5 1.8.7 2.8.7 1.4-.1 2.5-.6 3.2-1.6.6-.7.9-1.7 1-2.9.6.4 1.1.9 1.4 1.5.5 1.1.5 2.8-.9 4.2-1.2 1.2-2.7 1.7-4.9 1.7-2.5 0-4.4-.8-5.6-2.4C4.4 16.5 3.8 14.4 3.8 12s.6-4.5 1.8-6c1.2-1.6 3.1-2.4 5.6-2.4 2.5 0 4.4.8 5.7 2.4.6.8 1.1 1.7 1.4 2.9l1.8-.5c-.4-1.4-1-2.6-1.8-3.6C16.6 2.8 14.2 1.8 11.2 1.8 8.2 1.8 5.8 2.8 4.2 4.8 2.8 6.6 2 9 2 12s.8 5.4 2.2 7.2c1.6 2 4 3 7 3 2.7 0 4.6-.7 6.1-2.2 2-2 1.9-4.5 1.3-6-.5-1.1-1.4-2-2.7-2.9zm-4.6 4.4c-1.1.1-2.2-.4-2.3-1.4 0-.8.6-1.6 2.3-1.7h.6c.6 0 1.2.1 1.8.2-.2 2.4-1.3 2.8-2.4 2.9z"/></svg>',
    "aitr": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2l1.9 5.6L19.5 9.5l-5.6 1.9L12 17l-1.9-5.6L4.5 9.5l5.6-1.9zM19 14l.9 2.6 2.6.9-2.6.9L19 21l-.9-2.6-2.6-.9 2.6-.9zM5 15l.7 1.8 1.8.7-1.8.7L5 20l-.7-1.8-1.8-.7 1.8-.7z"/></svg>',
    "dc": '<svg class="ai" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M19.3 5.4A16.5 16.5 0 0 0 15.2 4l-.5 1a15 15 0 0 0-5.4 0l-.5-1a16.4 16.4 0 0 0-4.1 1.4C2.1 9.3 1.4 13.1 1.8 16.9a16.6 16.6 0 0 0 5 2.6l1.1-1.7a10.7 10.7 0 0 1-1.7-.8l.4-.3a11.8 11.8 0 0 0 10.2 0l.4.3-1.7.8 1.1 1.7a16.5 16.5 0 0 0 5-2.6c.5-4.4-.8-8.2-2.3-11.5zM8.5 14.6c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2zm7 0c-1 0-1.8-.9-1.8-2s.8-2 1.8-2 1.8.9 1.8 2-.8 2-1.8 2z"/></svg>',
}
IMAGES = {
    "switcher": {"src": "/assets/img/app-switcher.webp", "w": 1080, "h": 840},
}


# ------------------------------------------------------------------ content
ONLY = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--lang=")]     # --lang=en: build one language while editing


def load_content():
    out = {}
    for code in cfg.LANGS:
        if ONLY and code not in ONLY[0].split(","):
            continue
        p = os.path.join(HERE, "content", f"{code}.yaml")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                out[code] = yaml.safe_load(f)
    if cfg.DEFAULT_LANG not in out:
        sys.exit("src/content/en.yaml is missing")
    return out


def flat_keys(d, prefix=""):
    keys = set()
    if isinstance(d, dict):
        for k, v in d.items():
            keys.add(prefix + str(k))
            keys |= flat_keys(v, prefix + str(k) + ".")
    return keys


def validate(content):
    """Every language must have every UI string English has (pages may be a subset)."""
    ref = flat_keys(content["en"]["ui"])
    problems = []
    for code, c in content.items():
        if code == "en":
            continue
        missing = sorted(ref - flat_keys(c.get("ui", {})))
        if missing:
            problems.append(f"{code}: ui keys missing: {', '.join(missing[:12])}{' …' if len(missing) > 12 else ''}")
        for pid, pg in (c.get("pages") or {}).items():
            if pid not in content["en"]["pages"] and not pg.get("single"):
                problems.append(f"{code}: page '{pid}' does not exist in en.yaml (or mark it single: true)")
            for k in ("title", "description", "blocks"):
                if not pg.get(k):
                    problems.append(f"{code}: page '{pid}' has no {k}")
    if not getattr(cfg, "LEGAL_NAME", "").strip():
        problems.append("warn config: LEGAL_NAME is empty (Terms/Privacy/Refund need your legal name for Paddle)")
    if not cfg.EMAIL.strip():
        problems.append("warn config: EMAIL is empty (Paddle needs a contact email reachable from the home page)")
    for code, c in content.items():
        for pid, pg in (c.get("pages") or {}).items():
            t, d = pg.get("title", ""), pg.get("description", "")
            if len(t) > 70:
                problems.append(f"warn {code}/{pid}: title is {len(t)} chars (keep ≤ 65)")
            if len(d) > 165 and not code.startswith("zh"):
                problems.append(f"warn {code}/{pid}: description is {len(d)} chars (keep ≤ 160)")
    return problems


# ------------------------------------------------------------------ urls
def path_of(lang, pid):
    base = "/" if lang == cfg.DEFAULT_LANG else f"/{lang}/"
    if pid == "home":
        return base
    return f"{base}{pid}/"


def out_file(lang, pid):
    p = path_of(lang, pid).strip("/")
    return os.path.join(ROOT, *(p.split("/") if p else []), "index.html")


# ------------------------------------------------------------------ helpers
def mark(v):
    s = str(v)
    rep = {"✓": '<span class="y" aria-label="yes">✓</span>', "✕": '<span class="n" aria-label="no">✕</span>',
           "~": '<span class="m" aria-label="partly">~</span>'}
    if s.strip() in rep:
        return Markup(rep[s.strip()])
    for k, r in rep.items():
        if s.startswith(k + " "):
            return Markup(r + " " + s[2:])
    return Markup(s)


def slugify(text):
    t = re.sub(r"<[^>]+>", "", text).strip().lower()
    t = re.sub(r"[^\w\s-]", "", t, flags=re.U)
    return re.sub(r"[\s_]+", "-", t)[:60] or "s"


def legal_fill(t):
    """%LEGAL_NAME% / %CONTACT% placeholders used by the legal pages (filled from config.py)."""
    if "%" not in t:
        return t
    tg = f"Telegram [@{cfg.TELEGRAM_USER}](https://t.me/{cfg.TELEGRAM_USER})"
    email = cfg.EMAIL.strip()
    contact = f"email at [{email}](mailto:{email}) or on {tg}" if email else f"message on {tg}"
    return t.replace("%LEGAL_NAME%", cfg.LEGAL_NAME.strip() or "the GlotChat team").replace("%CONTACT%", contact)


def render_md(md_text):
    html = markdown.markdown(legal_fill(md_text), extensions=["tables", "sane_lists"])
    toc, seen = [], set()

    def h2(m):
        title = m.group(1)
        sid = slugify(title)
        while sid in seen:
            sid += "-2"
        seen.add(sid)
        toc.append((sid, re.sub(r"<[^>]+>", "", title)))
        return f'<h2 id="{sid}">{title}</h2>'
    html = re.sub(r"<h2>(.*?)</h2>", h2, html)
    html = html.replace("<table>", '<div class="tbl-wrap"><table class="tbl">').replace("</table>", "</table></div>")
    return html, toc


def words(text, lang):
    plain = re.sub(r"<[^>]+>", " ", text)
    if lang.startswith("zh"):
        return len(re.findall(r"[一-鿿]", plain)) // 2 + len(re.findall(r"[A-Za-z]+", plain))
    return len(re.findall(r"\w+", plain, flags=re.U))


def ld(obj):
    return Markup(json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))


# ------------------------------------------------------------------ build
MILLION = {"en": " million", "es": " millones", "pt": " milhões", "tr": " milyon", "ru": " млн", "ar": " مليون"}
def fmt_chars(n, lang):
    """2,000,000 -> "2 million" / "200 万"; 50,000 -> "50,000" / "5 万" (plan cards, trial line)"""
    n = int(n)
    dec = "." if lang in ("en", "ar") else ","
    if lang.startswith("zh"):
        if n >= 10000:
            x = n / 10000
            return (f"{x:.1f}".rstrip("0").rstrip(".")) + (" 萬" if lang == "zh-hant" else " 万")
        return f"{n:,}"
    if n >= 1_000_000:
        x = f"{n / 1_000_000:.1f}".rstrip("0").rstrip(".").replace(".", dec)
        return x + MILLION.get(lang, " million")
    sep = {"en": ",", "ar": ",", "ru": " "}.get(lang, ".")
    return f"{n:,}".replace(",", sep)


def build(make_og=True):
    content = load_content()
    problems = validate(content)
    errors = [p for p in problems if not p.startswith("warn")]
    for p in problems:
        print(("  ! " if p in errors else "  · ") + p)
    if errors:
        sys.exit("fix the content errors above")

    en_pages = content["en"]["pages"]
    page_ids = list(en_pages)
    for c in content.values():                    # + pages written for one language only (single: true)
        page_ids += [pid for pid in (c.get("pages") or {}) if pid not in page_ids]
    available = {pid: [l for l in cfg.LANGS if l in content and pid in (content[l].get("pages") or {})] for pid in page_ids}

    env = Environment(loader=FileSystemLoader(os.path.join(HERE, "templates")), autoescape=True,
                      trim_blocks=False, lstrip_blocks=False)
    env.filters["mark"] = mark
    from line_icons import ico, lead_ico
    env.filters["ico"] = ico
    env.filters["lead_ico"] = lead_ico
    tpl = env.get_template("page.html")

    def asset_hash():
        h = hashlib.sha1()
        for p in ("assets/css/style.css", "assets/js/main.js", "assets/js/demo.js", "assets/js/try.js"):
            with open(os.path.join(ROOT, p), "rb") as f:
                h.update(f.read())
        return h.hexdigest()[:8]
    version = asset_hash()

    # demo clips are cached for a year under their name, so a re-recorded clip needs a new address:
    # ?v= changes whenever any media file changes (name or size)
    mh = hashlib.sha1()
    for fn in sorted(os.listdir(os.path.join(ROOT, "assets", "media"))):
        mh.update(f"{fn}:{os.path.getsize(os.path.join(ROOT, 'assets', 'media', fn))};".encode())
    mv = mh.hexdigest()[:8]
    global MEDIA_V
    MEDIA_V = mv

    today = dt.date.today().isoformat()
    lastmod = load_lastmod()
    generated, sitemap = [], []
    og_jobs = []
    stats = {}

    for lang, c in content.items():
        L = dict(cfg.LANGS[lang], code=lang)
        ui = c["ui"]
        pages = c.get("pages") or {}

        def link(pid, _lang=lang):
            pid = pid.strip("/")
            if pid == "" or pid == "home":
                pid = "home"
            if pid in available and _lang in available[pid]:
                return path_of(_lang, pid)
            if pid in available and "en" in available[pid]:
                return path_of("en", pid)
            return path_of(_lang, pid)

        def reg(pid):
            p = pages.get(pid) or en_pages.get(pid)
            return {"short": p.get("short") or p.get("title"), "description": p.get("description", ""),
                    "icon": p.get("icon", "📄"), "h1": re.sub(r"<[^>]+>", "", next((b.get("h1", "") for b in p["blocks"] if b.get("h1")), p.get("title")))}
        registry = {pid: reg(pid) for pid in page_ids if pid in pages or pid in en_pages}
        industries = [dict(slug=pid.split("/", 1)[1], name=(pages.get(pid) or en_pages[pid]).get("short"),
                           short=(pages.get(pid) or en_pages[pid]).get("nav_sub", ""), icon=(pages.get(pid) or en_pages[pid]).get("icon", ""))
                      for pid in page_ids if pid.startswith("for/")]
        guides = [dict(id=pid, **registry[pid]) for pid in page_ids if pid.startswith("guides/") and pid in registry]

        contacts = []
        if cfg.WHATSAPP_NUMBER:
            contacts.append({"label": "WhatsApp", "href": f"https://wa.me/{cfg.WHATSAPP_NUMBER}", "ext": True})
        if cfg.WECHAT_ID and lang.startswith("zh"):
            contacts.append({"label": f"微信 {cfg.WECHAT_ID}", "href": "#", "copy": cfg.WECHAT_ID})
        if cfg.EMAIL:
            contacts.append({"label": cfg.EMAIL, "href": f"mailto:{cfg.EMAIL}"})

        if lang in MORE:
            ui["trustline"] = MORE[lang]["trust"]
            ui["ptop"] = MORE[lang]["ptop"]
        gc = {"lang": lang, "vlang": L.get("media", lang), "tg": cfg.TELEGRAM_USER, "msg": ui["msg"], "plans": {k: v["name"] for k, v in ui["plans"].items()},
              "copied": ui["copied"], "langs": list(available["home"]), "default": cfg.DEFAULT_LANG, "mv": mv}

        for pid, page in pages.items():
            page = dict(page)
            url = cfg.SITE + path_of(lang, pid)
            blocks = []
            toc = []
            for b in page["blocks"]:
                b = dict(b)
                if b["type"] == "dl_hero" and lang in MORE:
                    b.update(MORE[lang]["dl"])
                if b["type"] == "prose":
                    b["html"], t = render_md(b["md"])
                    toc += t
                elif b["type"] == "html" and "md" in b:
                    b["html"], _ = render_md(b["md"])
                blocks.append(b)
            if pid == "pricing":                   # one short top (title + $29 next to the others' price), then the plans
                assert [b["type"] for b in blocks] == ["hero", "plans", "table", "faq"]
                punch = next(b for b in pages["home"]["blocks"] if b["type"] == "price_punch")
                blocks = [dict(blocks[1], top=punch)] + blocks[2:]
            page["blocks"] = blocks
            if page.get("article"):
                upd = str(page.get("updated") or today)
                page["updated"] = upd
                page["updated_h"] = upd
                txt = " ".join(b.get("html", "") for b in blocks)
                page["read_min"] = max(2, round(words(txt, lang) / 200))

            alts = [{"hreflang": cfg.LANGS[l]["hreflang"], "url": cfg.SITE + path_of(l, pid), "og": cfg.LANGS[l]["og"]}
                    for l in available.get(pid, [lang])]
            # Chinese readers across Asia: Hong Kong / Taiwan / Macau -> Traditional, Singapore / Malaysia / China -> Simplified
            alts += [{"hreflang": rg, "url": cfg.SITE + path_of(l, pid), "og": None}
                     for l in available.get(pid, [lang]) for rg in REGIONS.get(l, ())]
            if not page.get("special") and "en" in available.get(pid, []):
                alts.append({"hreflang": "x-default", "url": cfg.SITE + path_of("en", pid), "og": None})
            if page.get("special") or page.get("single"):
                alts = []
            lang_menu = [{"code": l, "name": cfg.LANGS[l]["name"], "hreflang": cfg.LANGS[l]["hreflang"],
                          "html": cfg.LANGS[l]["html"],
                          "url": path_of(l, pid) if l in available.get(pid, []) and not page.get("special") else path_of(l, "home")}
                         for l in cfg.LANGS if l in content]

            # breadcrumbs
            crumbs = [{"name": ui["breadcrumb_home"], "url": link("home")}]
            if pid.startswith("guides/"):
                crumbs.append({"name": ui["nav"]["guides"], "url": link("guides")})
            if pid not in ("home", "404"):
                crumbs.append({"name": page.get("short") or page["title"], "url": path_of(lang, pid)})

            og_rel = f"/assets/og/{lang}-{pid.replace('/', '-')}.jpg"
            og_jobs.append({"file": os.path.join(ROOT, og_rel.lstrip("/")), "lang": lang, "dir": L["dir"],
                            "kicker": page.get("og_kicker") or ui["og_kicker"],
                            "title": re.sub(r"<[^>]+>", "", page.get("og_heading") or registry.get(pid, {}).get("h1") or page["title"]),
                            "sub": page.get("og_sub") or ui["og_sub"], "chips": ui["og_chips"]})

            jsonld = ld(make_jsonld(lang, pid, page, url, crumbs, ui, og_rel, blocks))
            vlang = L.get("media", lang)      # demo videos exist per website language (繁體 uses 简体)
            preload = None                    # (desktop image, phone image) of the first big picture
            demo_url = f"/{lang}/demo/" if load_demo(lang, ui) else None
            if blocks and blocks[0]["type"] == "hero_home":
                first = blocks[0]["chapters"][0]["id"]
                preload = (f"/assets/media/{first}-{vlang}-land.webp?v={mv}", f"/assets/media/{first}-{vlang}-port.webp?v={mv}")
            elif blocks and blocks[0].get("media", "").startswith("img:"):
                preload = (IMAGES[blocks[0]["media"].split(":")[1]]["src"], None)
            elif blocks and blocks[0].get("media", "").startswith("video:"):
                name = blocks[0]["media"].split(":")[1]
                preload = (f"/assets/media/{name}-{vlang}-land.webp?v={mv}", f"/assets/media/{name}-{vlang}-port.webp?v={mv}")

            html = tpl.render(
                fmt_chars=lambda n, _l=lang: fmt_chars(n, _l),
                cfg=cfg, L=L, lang=lang, ui=ui, page=page, page_id=pid, url=url, alternates=alts,
                lang_menu=lang_menu, link=link, home_url=link("home"), tg=f"https://t.me/{cfg.TELEGRAM_USER}", dl=cfg.DOWNLOAD,
                icon_tg=ICON_TG, icons=ICONS, brand=BRAND, industries=industries, guides=guides, registry=registry, crumbs=crumbs,
                og_image=cfg.SITE + og_rel, jsonld=jsonld,
                gc=ld(dict(gc, alts={l: path_of(l, pid) for l in available.get(pid, [])})), v=version, vlang=vlang, images=IMAGES,
                toc=toc, contacts=contacts, preload=preload, mv=mv, arr='←' if L['dir'] == 'rtl' else '→', demo_url=demo_url,
                demo_link=DEMO_LINKS.get(lang), peek=peek_of(lang, pid, ui))
            html = re.sub(r"\n\s*\n+", "\n", html)
            dest = os.path.join(ROOT, "404.html") if pid == "404" else out_file(lang, pid)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "w", encoding="utf-8", newline="\n") as f:
                f.write(html)
            rel = os.path.relpath(dest, ROOT).replace("\\", "/")
            generated.append(rel)
            touch_lastmod(lastmod, rel, html, today)
            stats[lang] = stats.get(lang, 0) + 1
            if pid == "home" and demo_url:
                generated.append(write_try(env, lang, L, ui, link, version, gc, cfg.SITE + og_rel))
                stats[lang] += 1
            if not page.get("special") and "noindex" not in (page.get("robots") or ""):
                sitemap.append((pid, lang, rel))

    if ONLY:                                       # a one-language build: the other languages' files stay as they are
        print(f"built {len(generated)} pages ({ONLY[0]} only) — build all languages before committing")
        if make_og:
            render_og(og_jobs)
        return
    clean_old(generated)
    save_lastmod({k: v for k, v in lastmod.items() if k in generated})
    write_sitemap(sitemap, available, lastmod)
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /src/\nDisallow: /_tools/\n\nSitemap: {cfg.SITE}/sitemap.xml\n")
    write_llms(content["en"], available, content.get("zh"))
    with open(MANIFEST, "w", encoding="utf-8") as f:
        json.dump(sorted(generated), f, indent=0)
    if make_og:
        render_og(og_jobs)
    print(f"built {len(generated)} pages for {cfg.SITE}: " + ", ".join(f"{k} {v}" for k, v in stats.items()))


DEMO_LINKS = {"zh": "/zh/demo/", "zh-hant": "/zh/demo/"}      # 繁體 pages open the 简体 demo (like the app itself)
PEEK_APPS = [("telegram", 5), ("messenger", 7), ("instagram", 8), ("discord", 9), ("band", 10), ("threads", 11), ("tiktok", 12),
             ("english", 3), ("spanish", 1), ("arabic", 2), ("russian", 0), ("portuguese", 7), ("middle-east", 2), ("latin", 1), ("europe", 6)]


with open(os.path.join(HERE, "demo", "more-langs.yaml"), encoding="utf-8") as _f:
    MORE = yaml.safe_load(_f)
OWN_CHATS = {                                      # two customers the demo does not have
    "cn": {"name": "陈晓", "code": "ZH", "items": [{"t": "你好，这款鞋还有货吗？"}, {"x": "有的，黑色和白色都有。"}, {"t": "如果我订 200 双，多少钱？"}]},
    "id": {"name": "Dewi", "code": "ID", "items": [{"t": "Halo, tas ini masih ada?"}, {"x": "Masih ada. Bisa kami kirim hari ini."}, {"t": "Ongkos kirim ke Jakarta berapa?"}]}}


def peek_of(lang, pid, ui):
    """The demo chat a page shows and opens: Telegram's page a Telegram chat, the Arabic page an Arabic customer…"""
    if pid in ("404", "download"):
        return None
    with open(os.path.join(HERE, "demo", "zh.json"), encoding="utf-8") as f:
        chats = json.load(f)["chats"]
    rail = [("wa", "wa"), ("tg", "tg"), ("ms", "ms"), ("ig", "ig"), ("dc", "dc"), ("band", "bd"), ("th", "th"), ("tt", "tt")]
    if lang not in DEMO_LINKS:                     # no clickable demo in this language: the box leads to the download page
        W = MORE[lang]
        app = "band" if "band" in pid else "th" if "threads" in pid else "tg" if "telegram" in pid else "wa"
        want = {"en": [("chinese-", "cn"), ("indonesian", "id"), ("turkish", 4), ("french", 6), ("korean", 10), ("vietnamese", 12), ("arabic", 2), ("spanish", 1), ("portuguese", 7), ("band", 10), ("threads", 11)]}.get(lang, [("translate/", 3)])
        n = next((i for word, i in want if word in pid), 7 if lang == "ru" else 0)
        c, w = {**OWN_CHATS, **dict(enumerate(chats))}[n], W["chats"][n]
        s = dict(W["peek"], app=app, name=c["name"], place=W["places"][n], code=c["code"], t=c["items"][0]["t"], out=c["items"][1]["x"], x=w[0], draft=w[1], more=None, rail=rail, href=path_of(lang, "download"))
        if len(w) > 2:
            s["more"], s["more_x"] = c["items"][2]["t"], w[2]
        return s
    n = next((i for word, i in PEEK_APPS if word in pid), 0)
    c = chats[n]
    m = c["items"][0]                              # always a plain text message
    out = c["items"][1]                            # what was really answered to it
    s = {"app": c["app"], "name": c["name"], "place": c["place"], "code": c["code"], "t": m["t"], "x": m["x"]["d"], "draft": out["t"], "out": out["x"],
         "q": f"?chat={n}" if n else "", "more": None, "rail": rail}
    u = ui["demo"]
    s.update(href=DEMO_LINKS[lang] + s["q"], live=u["peek_live"], mine=u["mine"], go_h=u["peek_h"], go_p=u["peek_p"], band_h=u["band_h"], band_p=u["band_p"], band_btn=u["band_btn"])
    last = c["items"][2]
    if last["k"] == "in" and "\n" not in last["t"] and len(last["t"]) < 60:
        s["more"], s["more_x"] = last["t"], last["x"]["d"]
    if lang == "zh-hant":
        from make_zh_hant import convert
        for k in [k for k in ("place", "x", "draft", "more_x") if k in s]:
            s[k] = convert(s[k]).split("\n", 1)[1]
    return s


def load_demo(lang, ui):
    """The clickable GlotChat on the home page: prepared chats with every AI's saved answer (src/demo/<lang>.json, made by
    glotchat-license scripts/demo-translate.mjs). A language without this file keeps the demo video."""
    p = os.path.join(HERE, "demo", lang + ".json")
    if not os.path.exists(p) or "demo" not in ui:
        return None
    with open(p, encoding="utf-8") as f:
        chats = json.load(f)["chats"]
    u = ui["demo"]
    apps = [("wa", "WhatsApp", "wa"), ("tg", "Telegram", "tg"), ("ms", "Facebook", "ms"), ("ig", "Instagram", "ig"),
            ("dc", "Discord", "dc"), ("band", "BAND", "bd"), ("th", "Threads", "th"), ("tt", "TikTok", "tt")]
    engines = [("d", "DeepSeek", "deepseek"), ("g", "ChatGPT", "openai"), ("m", "Gemini", "gemini"), ("c", "Claude", "claude"), ("q", "Qwen", "qwen")]
    for c in chats:                                # a missing answer must never reach the page
        for m in c["items"] + [c["draft"], c["reply"]]:
            ok = m["x"] if isinstance(m["x"], str) else all(m["x"].get(e[0]) for e in engines)
            assert ok, f"demo/{lang}: no translation for {m['t']}"
        assert all(c["draft"].get("b", {}).get(e[0]) for e in engines), f"demo/{lang}: no back-translation for {c['draft']['t']}"
    return ld({"ui": u, "chats": chats, "apps": [{"k": k, "name": n, "icon": ICONS[i], "accounts": u["accounts"].get(k, [u["account"]])} for k, n, i in apps],
               "engines": [{"k": k, "name": n} for k, n, _ in engines], "marks": dict({k: BRAND[b] for k, _, b in engines}, tr=ICONS["aitr"])})


def write_try(env, lang, L, ui, link, version, gc, og_image):
    """/zh/demo/: GlotChat's real screens as a full page (assets/demo-app, made by make_demo_app.py), and its frame /demo-app/."""
    d = json.loads(load_demo(lang, ui))
    with open(os.path.join(HERE, "demo", lang + ".json"), encoding="utf-8") as f:
        templates = json.load(f)["templates"]
    for t in templates:                            # a missing answer must never reach the page
        for code, a in t["l"].items():
            assert all(a["x"].get(e["k"]) and a["b"].get(e["k"]) for e in d["engines"]), f"demo/{lang}: {t['title']} {code} is not translated by every AI"
    src = lambda f: os.path.join(HERE, "demo", "app", f)
    with open(src("from-app.json"), encoding="utf-8") as f:
        app = json.load(f)
    with open(src("state.json"), encoding="utf-8") as f:
        state = json.load(f)
    data = dict(d, templates=templates, state=state, version=app["version"], changelog=app["changelog"],
                proxy="socks5://demo:demo123@203.0.113.25:1080", proxyIp="203.0.113.25")      # an address reserved for examples (RFC 5737)
    folder = os.path.join(ROOT, "assets", "demo-app")
    with open(os.path.join(folder, "data.js"), "w", encoding="utf-8", newline="\n") as f:
        f.write("window.GD=" + ld(data) + ";")
    h = hashlib.sha1()
    for fn in sorted(os.listdir(folder)):
        if os.path.isfile(os.path.join(folder, fn)):
            with open(os.path.join(folder, fn), "rb") as f:
                h.update(f.read())
    with open(src("index.html"), encoding="utf-8") as f:
        frame = f.read().replace("{BODY}", app["body"]).replace("{A}", "/assets/demo-app/").replace("{V}", h.hexdigest()[:8])
    os.makedirs(os.path.join(ROOT, "demo-app"), exist_ok=True)
    with open(os.path.join(ROOT, "demo-app", "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(frame)
    url = f"/{lang}/demo/"
    html = env.get_template("try.html").render(cfg=cfg, L=L, lang=lang, ui=ui, link=link, v=version, url=cfg.SITE + url, og_image=og_image, demo=load_demo(lang, ui), dl=cfg.DOWNLOAD,
                                               gc=ld(dict(gc, alts={lang: url})), gct=ld({"app": "/demo-app/", "phone": "/assets/js/demo.js?v=" + version, "dl": link("download"), "home": link("home"), "why": ui["demo"]["why"]}))
    rel = f"{lang}/demo/index.html"
    os.makedirs(os.path.join(ROOT, lang, "demo"), exist_ok=True)
    with open(os.path.join(ROOT, rel), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    return rel


def make_jsonld(lang, pid, page, url, crumbs, ui, og_rel, blocks):
    S = cfg.SITE
    hl = cfg.LANGS[lang]["hreflang"]
    org = {"@type": "Organization", "@id": S + "/#org", "name": "GlotChat", "alternateName": "Glot Chat",
           "url": S + "/", "description": "Maker of GlotChat, the all-in-one messenger with translation for Windows.",
           "logo": {"@type": "ImageObject", "url": S + "/assets/img/icon-512.png", "width": 512, "height": 512},
           "sameAs": [f"https://t.me/{cfg.TELEGRAM_USER}", *cfg.SAME_AS],
           "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "url": f"https://t.me/{cfg.TELEGRAM_USER}",
                            "availableLanguage": ["English", "Chinese", "Arabic", "Turkish", "Spanish", "Portuguese", "Russian"]}}
    # alternateName: what GlotChat is, in the words people search ("GlotChat – All-in-One Messenger")
    site = {"@type": "WebSite", "@id": S + "/#website", "url": S + "/", "name": "GlotChat",
            "alternateName": ["Glot Chat", "GlotChat All-in-One Messenger", "GlotChat Messenger"],
            "inLanguage": [cfg.LANGS[l]["hreflang"] for l in cfg.LANGS], "publisher": {"@id": S + "/#org"}}
    webpage = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": page["title"],
               "description": page["description"], "inLanguage": hl, "isPartOf": {"@id": S + "/#website"},
               "primaryImageOfPage": {"@type": "ImageObject", "url": S + og_rel}}
    graph = [org, site, webpage]
    if len(crumbs) > 1:
        graph.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"], "item": S + c["url"]} for i, c in enumerate(crumbs)]})
        webpage["breadcrumb"] = {"@id": url + "#breadcrumb"}
    if page.get("app", True) and not page.get("special") and not pid.startswith(("privacy", "terms", "refund")):
        pricing_url = S + path_of(lang, "pricing")
        graph.append({
            "@type": "SoftwareApplication", "@id": S + f"/#app-{lang}", "name": "GlotChat",
            "alternateName": "GlotChat All-in-One Messenger",
            "url": S + path_of(lang, "home"), "operatingSystem": cfg.FACTS["os"],
            "applicationCategory": "BusinessApplication", "applicationSubCategory": "Communication",
            "description": ui["app_description"], "image": S + og_rel, "inLanguage": hl,
            "featureList": ui["feature_list"], "publisher": {"@id": S + "/#org"},
            "downloadUrl": cfg.DOWNLOAD["url"], "installUrl": S + path_of(lang, "download"),
            "softwareVersion": cfg.DOWNLOAD["version"], "fileSize": f"{cfg.DOWNLOAD['size_mb']}MB",
            "softwareRequirements": "Windows 10 or Windows 11, 64-bit", "memoryRequirements": "4 GB RAM",
            "storageRequirements": "2 GB free disk space",
            # every plan, yearly (ANN) and monthly (MON)
            "offers": [{"@type": "Offer", "name": ui["plans"][p["id"]]["name"] + (" (" + ui.get("period_m", "Monthly") + ")" if unit == "MON" else ""),
                        "price": str(amount), "priceCurrency": "USD", "url": pricing_url, "availability": "https://schema.org/InStock",
                        "category": "subscription",
                        "priceSpecification": {"@type": "UnitPriceSpecification", "price": str(amount),
                                               "priceCurrency": "USD", "unitCode": unit, "referenceQuantity":
                                               {"@type": "QuantitativeValue", "value": 1, "unitCode": unit}}}
                       for p in cfg.PLANS for unit, amount in (("ANN", p["price"]), ("MON", p["month"]))]})
        webpage["about"] = {"@id": S + f"/#app-{lang}"}
    if page.get("article"):
        graph.append({"@type": "Article", "@id": url + "#article", "headline": re.sub(r"<[^>]+>", "", page.get("og_heading") or page["title"])[:110],
                      "description": page["description"], "inLanguage": hl, "image": S + og_rel,
                      "datePublished": str(page.get("published") or page["updated"]), "dateModified": page["updated"],
                      "author": {"@id": S + "/#org"}, "publisher": {"@id": S + "/#org"},
                      "mainEntityOfPage": {"@id": url + "#webpage"}})
    # the demo clips of the page, for Google's video results
    vlang = cfg.LANGS[lang].get("media", lang)
    vids = []
    for b in blocks:
        if b["type"] == "hero_home":
            vids += [(c["id"], c["label"], c["cap"]) for c in b["chapters"]]
        elif b["type"] == "showcase":
            vids += [(r["media"].split(":")[1], r["h"], r["p"]) for r in b.get("rows", []) if r["media"].startswith("video:")]
    seen = set()
    for scene, name, desc in vids:
        if scene in seen:
            continue
        seen.add(scene)
        graph.append({"@type": "VideoObject", "@id": url + "#video-" + scene,
                      "name": "GlotChat – " + re.sub(r"<[^>]+>", "", name), "description": re.sub(r"<[^>]+>", "", desc),
                      "inLanguage": hl, "thumbnailUrl": S + f"/assets/media/{scene}-{vlang}-land.webp?v={MEDIA_V}",
                      "contentUrl": S + f"/assets/media/{scene}-{vlang}-land.mp4?v={MEDIA_V}", "uploadDate": MEDIA_DATE,
                      "publisher": {"@id": S + "/#org"}})
    faq = [b for b in blocks if b["type"] == "faq"]
    if faq:
        items = [it for b in faq for it in b["items"]]
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "inLanguage": hl, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", _html.unescape(a))}}
            for q, a in items]})
    return {"@context": "https://schema.org", "@graph": graph}


def clean_old(generated):
    """Delete pages a previous build made that this build didn't (renamed/removed pages)."""
    try:
        with open(MANIFEST, encoding="utf-8") as f:
            old = json.load(f)
    except Exception:
        old = []
    keep = set(generated)
    for rel in old:
        if rel in keep or not rel.endswith(".html"):
            continue
        p = os.path.join(ROOT, rel)
        if os.path.isfile(p):
            os.remove(p)
            d = os.path.dirname(p)
            while d != ROOT and os.path.isdir(d) and not os.listdir(d):
                os.rmdir(d)
                d = os.path.dirname(d)


LASTMOD = os.path.join(HERE, "lastmod.json")


def load_lastmod():
    """{output file: {"hash", "date"}}: the date each page's HTML last really changed.

    A sitemap that says "changed today" for every page on every build teaches Google to ignore
    <lastmod>; with real dates it can tell which pages are worth crawling again."""
    try:
        with open(LASTMOD, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def touch_lastmod(lastmod, rel, html, today):
    h = hashlib.sha1(html.encode("utf-8")).hexdigest()[:16]
    old = lastmod.get(rel)
    if old and old["hash"] == h:
        return
    date = today
    if old is None:  # first time recorded: if the page is the same as in the last commit, use that commit's date
        committed = subprocess.run(["git", "show", f"HEAD:{rel}"], cwd=ROOT, capture_output=True)
        if committed.returncode == 0 and hashlib.sha1(committed.stdout).hexdigest()[:16] == h:
            r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", rel], cwd=ROOT, capture_output=True, text=True)
            date = r.stdout.strip() or today
    lastmod[rel] = {"hash": h, "date": date}


def save_lastmod(lastmod):
    with open(LASTMOD, "w", encoding="utf-8", newline="\n") as f:
        json.dump(dict(sorted(lastmod.items())), f, indent=0)


def write_sitemap(entries, available, lastmod):
    S = cfg.SITE
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for pid, lang, rel in entries:
        if pid == "404":
            continue
        out.append("  <url>")
        out.append(f"    <loc>{S}{path_of(lang, pid)}</loc>")
        out.append(f"    <lastmod>{lastmod[rel]['date']}</lastmod>")
        langs = available.get(pid, [])
        if len(langs) > 1:
            for l in langs:
                out.append(f'    <xhtml:link rel="alternate" hreflang="{cfg.LANGS[l]["hreflang"]}" href="{S}{path_of(l, pid)}"/>')
                for rg in REGIONS.get(l, ()):
                    out.append(f'    <xhtml:link rel="alternate" hreflang="{rg}" href="{S}{path_of(l, pid)}"/>')
            if "en" in langs:  # Chinese-only guides have no English page to be the default
                out.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{S}{path_of("en", pid)}"/>')
        out.append("  </url>")
    out.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")


REGIONS = {"zh": ("zh-CN", "zh-SG", "zh-MY"), "zh-hant": ("zh-HK", "zh-TW", "zh-MO")}


def write_llms(en, available, zh=None):
    """llms.txt — a plain summary that AI assistants (ChatGPT, Perplexity, Copilot, …) can read."""
    S = cfg.SITE
    ui = en["ui"]
    lines = [f"# GlotChat", "",
             "> All-in-one messenger for Windows (Chinese name: GlotChat 聚合聊天翻译软件) that runs many WhatsApp, WhatsApp Business, "
             "Telegram, Messenger, Instagram, Discord, BAND, Threads and TikTok accounts in one window — each isolated, with its own "
             "notifications and proxy — and translates every chat both ways with top AI (DeepSeek, ChatGPT, Gemini, Claude, Qwen), plus voice "
             "notes and text in photos, with a check of every translation before it is sent.", "",
             "GlotChat is a Windows desktop app — an all-in-one messenger for business, popular with Chinese cross-border sellers, "
             "foreign-trade teams and overseas Chinese businesses. It opens the official websites of WhatsApp, Telegram, Facebook "
             "Messenger, Instagram, Discord, BAND, Threads and TikTok for each account in its own isolated session, unlimited accounts "
             "per app, and adds two-way translation of messages in every app: incoming messages appear translated under the original, "
             "replies written in the user's own language are translated before sending. Translation is done online by top AI models "
             "through GlotChat's server over an encrypted connection; message text is not stored (only character counts). Chat history "
             "stays on the user's PC, and voice-to-text and photo text recognition run on the PC. Before a reply is sent, it shows the "
             "translation translated back into the writer's language and checks that prices, numbers and links are unchanged. It is an "
             "independent product, not affiliated with WhatsApp, Meta, Telegram, TikTok or Discord.", "",
             "## Key facts", "",
             f"- Platform: {cfg.FACTS['os']} (64-bit)",
             "- Apps: WhatsApp, WhatsApp Business, Telegram, Facebook Messenger, Instagram Direct, Discord, BAND, Threads, TikTok direct messages (personal accounts; TikTok Shop seller center not supported); unlimited accounts of each in every plan. Not supported: LINE, Zalo, WeChat",
             f"- Accounts: tested with {cfg.FACTS['accounts_tested']} accounts at the same time; each uses about {cfg.FACTS['ram_per_account']} of memory; unused accounts can sleep",
             f"- Translation: every major language, both ways — online AI translation (DeepSeek, ChatGPT, Gemini, Claude or Qwen) included in every plan, no API key needed; DeepL with the user's own DeepL key on every paid plan; voice notes recognised in about {cfg.FACTS['voice_languages']} languages (WhatsApp, Telegram); text in photos (WhatsApp, Telegram, TikTok)",
             "- Business tools: quick replies written once in your language and translated for each customer (with a photo or video), back-translation check before sending, per-account names, colours, notifications and proxy, optional block on sending untranslated Chinese by mistake, Business plan on 3 PCs with a team code",
             f"- Free trial: {cfg.TRIAL_CHARS:,} characters of AI translation (DeepSeek, ChatGPT, Gemini, Claude, Qwen), unlimited accounts, no time limit, no payment — starts with one click in the app (\"Start my free trial\"), one trial per computer",
             f"- Download (Windows installer, version {cfg.DOWNLOAD['version']}, {cfg.DOWNLOAD['size_mb']} MB): {cfg.DOWNLOAD['url']} — install guide: {S}{path_of('en', 'download')}",
             "- Prices (paid in USDT " + cfg.PAY_NETWORKS + ", monthly or yearly): " + ", ".join(
                 f"{p['id']} {p['month']} USDT a month or {p['price']} USDT a year ({'unlimited' if p['accounts'] is None else 'up to ' + str(p['accounts'])} accounts per app, {p['chars'] / 1e6:g} million characters of AI translation a month, {p['pcs']} PC{'s' if p['pcs'] > 1 else ''})" for p in cfg.PLANS)
             + "; extra character packs can be bought; 14-day full refund",
             f"- Contact / purchase: Telegram https://t.me/{cfg.TELEGRAM_USER}",
             f"- Website languages: " + ", ".join(cfg.LANGS[l]["name"] for l in available["home"]), "",
             "## Pages", ""]
    for pid, p in en["pages"].items():
        if p.get("special"):
            continue
        lines.append(f"- [{p.get('short') or p['title']}]({S}{path_of('en', pid)}): {p['description']}")
    if zh:
        lines += ["", "## 中文页面 (Chinese pages)", ""]
        for pid, p in zh["pages"].items():
            if p.get("special"):
                continue
            lines.append(f"- [{p.get('short') or p['title']}]({S}{path_of('zh', pid)}): {p['description']}")
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")


def render_og(jobs):
    """1200×630 social preview per page, rendered with headless Chrome."""
    from playwright.sync_api import sync_playwright
    os.makedirs(os.path.join(ROOT, "assets", "og"), exist_ok=True)
    tpl = open(os.path.join(HERE, "templates", "og.html"), encoding="utf-8").read()
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for j in jobs:
            html = (tpl.replace("{{dir}}", j["dir"]).replace("{{lang}}", j["lang"])
                    .replace("{{kicker}}", _html.escape(j["kicker"])).replace("{{title}}", _html.escape(j["title"]))
                    .replace("{{sub}}", _html.escape(j["sub"]))
                    .replace("{{chips}}", "".join(f"<span>{_html.escape(c)}</span>" for c in j["chips"]))
                    .replace("{{root}}", ROOT.replace("\\", "/")))
            tmp = os.path.join(HERE, "templates", "_og_tmp.html")
            with open(tmp, "w", encoding="utf-8") as f:
                f.write(html)
            pg.goto("file:///" + tmp.replace("\\", "/"))
            pg.wait_for_timeout(120)
            pg.screenshot(path=j["file"], type="jpeg", quality=84)
        b.close()
    try:
        os.remove(os.path.join(HERE, "templates", "_og_tmp.html"))
    except OSError:
        pass
    print(f"rendered {len(jobs)} preview images")


if __name__ == "__main__":
    build(make_og="--no-og" not in sys.argv)
