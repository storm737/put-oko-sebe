# -*- coding: utf-8 -*-
"""Praznični ukrasi na naslovnoj: Deda Mraz u sankama sa irvasima i velika jelka (sopstveni SVG crteži).
Posle praznika: UKLJUCENO = False, pa  py build.py  — i ukrasa nema."""

UKLJUCENO = True

# jedan irvas u galopu, okrenut udesno; noge (.noga > .cevanica) pokreće style.css.
# Ubacuje se dvaput umesto <use>, jer Safari ne animira delove unutar <use>.
_IRVAS = """
  <path d="M184 37.2L183.3 36L182.3 34.5L181.1 32.7L179.9 30.8L178.7 28.8L177.6 26.8L176.8 24.9L176 22.9L175.3 20.7L174.7 18.6L174.1 16.4L173.7 14.3L173.5 12.2L173.5 10.2L173.7 8.2L174.1 6L174.8 3.8L175.5 1.5L176.4 -0.7L177.4 -2.8L178.3 -4.7L179.4 -6.5L180.8 -8.3L182.3 -10.2L183.9 -11.9L185.4 -13.5L186.7 -14.9L187.6 -15.9A1.5 1.5 0 0 0 185.6 -18.1L184.5 -17.2L183.1 -16.1L181.3 -14.7L179.4 -13.1L177.5 -11.3L175.6 -9.4L174.1 -7.3L172.8 -5.2L171.6 -2.9L170.5 -0.5L169.5 2L168.7 4.6L168.1 7.2L167.7 9.8L167.6 12.4L167.8 15L168.2 17.6L168.7 20.1L169.4 22.6L170.1 24.9L170.8 27.1L171.7 29.5L172.9 31.9L174.1 34.1L175.3 36.3L176.4 38.1L177.4 39.7L178 40.8ZM175 25.5L175.6 24.6L176.5 23.3L177.4 21.8L178.5 20.3L179.5 18.8L180.6 17.6L181.5 16.7L182.4 16L183.5 15.4L184.8 14.8L186.1 14.3L187.4 13.9L188.5 13.6L189.3 13.3A1.3 1.3 0 0 0 188.7 10.7L187.9 10.9L186.8 11L185.4 11.2L183.8 11.5L182.2 11.9L180.5 12.5L178.9 13.3L177.5 14.5L176.1 15.9L174.8 17.5L173.6 19.1L172.5 20.5L171.6 21.7L171 22.5ZM172.3 8.1L171.4 7.4L170.3 6.6L169 5.5L167.7 4.4L166.4 3.3L165.3 2.1L164.4 1L163.7 -0.3L163 -2L162.4 -3.9L161.9 -5.8L161.4 -7.6L161 -9.2L160.7 -10.3A1.3 1.3 0 0 0 158.1 -9.7L158.3 -8.6L158.5 -7.1L158.7 -5.2L159 -3.1L159.4 -1L160 1.1L160.8 3L161.8 4.8L163.1 6.4L164.5 7.8L165.9 9.1L167.2 10.3L168.2 11.2L168.9 11.9ZM175.7 -3L175.2 -4L174.5 -5.2L173.6 -6.6L172.7 -8.1L171.9 -9.6L171.2 -11.1L170.8 -12.4L170.5 -13.6L170.5 -15.1L170.5 -16.6L170.6 -18.2L170.8 -19.6L170.9 -20.9L171 -21.8A1.2 1.2 0 0 0 168.6 -22.2L168.4 -21.3L168.2 -20.1L167.8 -18.6L167.5 -17L167.2 -15.2L167.1 -13.4L167.2 -11.6L167.7 -9.9L168.3 -8.1L169.1 -6.3L170 -4.6L170.8 -3.1L171.4 -1.9L171.9 -1Z" fill="#8A6A4C" transform="translate(9 -1)"/>
  <g class="noga noga--z noga--d" style="transform-origin:70px 112px"><path d="M65.4 99.8L63.5 101.1L61 102.9L58.1 104.9L55 107.1L51.8 109.2L48.7 111.2L46 112.8L43.2 114.1L40.1 115.3L36.8 116.4L33.6 117.4L30.6 118.3L28.1 119L26.2 119.6L27.8 128.4L29.7 128.4L32.2 128.3L35.4 128.1L38.9 128L42.6 127.8L46.3 127.6L50 127.2L53.8 126.8L57.9 126.3L62 125.8L66 125.2L69.6 124.8L72.5 124.4L74.6 124.2Z" fill="#8E6347"/><g class="cevanica" style="transform-origin:27px 124px"><circle cx="27" cy="124" r="4.5" fill="#8E6347"/><path d="M23.5 121.1L22.7 122.3L21.5 123.9L20 125.9L18.4 128.1L16.8 130.5L15.2 132.9L13.9 135.3L12.8 137.8L11.9 140.5L11.1 143.1L10.4 145.6L9.8 147.9L9.3 149.8L8.9 151.1L15.1 152.9L15.5 151.5L16 149.6L16.7 147.4L17.4 145.1L18.2 142.7L19.1 140.5L20.1 138.7L21.3 136.9L22.8 135L24.5 133.1L26.3 131.2L28 129.5L29.4 128L30.5 126.9Z" fill="#8E6347"/><path d="M11.1 144.2L10.9 144.9L10.6 145.8L10.2 147L9.8 148.2L9.5 149.3L9.2 150.3L9 151L15 153L15.3 152.3L15.6 151.4L16 150.3L16.4 149.1L16.8 147.9L17.2 147L17.4 146.3Z" fill="#7A543C"/><path d="M8.6 150.9L15.4 153.1L14.3 162.2L4 158.8Z" fill="#45342A" stroke="#45342A" stroke-width="1.6" stroke-linejoin="round"/></g></g>
  <g class="noga noga--p noga--d" style="transform-origin:152px 108px"><path d="M148.3 119.4L150.8 119.7L154.2 120.2L158.4 120.7L163 121.3L167.7 121.9L172.3 122.5L176.6 122.9L180.6 123.1L184.6 123.1L188.4 123.1L192 123L195.2 122.9L197.8 122.8L199.7 122.7L200.3 113.3L198.3 112.9L195.7 112.6L192.6 112.2L189.3 111.7L185.9 111L182.5 110.2L179.4 109.1L176.2 107.7L172.5 105.9L168.6 103.8L164.7 101.6L161.1 99.6L158 97.8L155.7 96.6Z" fill="#8E6347"/><g class="cevanica" style="transform-origin:200px 118px"><circle cx="200" cy="118" r="4.8" fill="#8E6347"/><path d="M196.1 120.7L197 121.9L198.3 123.4L199.8 125L201.2 126.8L202.6 128.6L203.7 130.4L204.4 132L204.8 133.8L205.1 136.1L205.1 138.8L205.1 141.5L205 144L204.8 146.2L204.8 147.9L211.2 148.1L211.3 146.6L211.5 144.5L211.8 141.9L212 139L212.1 136L212 133L211.6 130L210.7 127.3L209.5 124.6L208.2 122.2L206.8 119.9L205.5 117.9L204.5 116.4L203.9 115.3Z" fill="#8E6347"/><path d="M204.6 140.4L204.6 141.1L204.6 142.2L204.7 143.5L204.7 144.9L204.7 146.1L204.8 147.2L204.8 148L211.2 148L211.2 147.2L211.3 146.1L211.3 144.9L211.3 143.5L211.4 142.2L211.4 141.1L211.4 140.4Z" fill="#7A543C"/><path d="M204.4 148L211.6 148L213.4 157L202.6 157Z" fill="#45342A" stroke="#45342A" stroke-width="1.6" stroke-linejoin="round"/></g></g>
  <path d="M56 98C44 94 38 82 42 76C52 76 62 84 66 94Z" fill="#F4E6D3"/>
  <path d="M52 108C53 90 72 85 94 89C116 93 133 88 144 74C153 62 157 50 164 42C171 34 183 33 191 39C200 45 211 51 218 58C224 64 221 73 212 73C203 74 196 73 189 73C183 80 180 91 177 103C173 119 160 128 143 129C124 130 110 122 94 125C74 129 52 128 52 108Z" fill="#B07F5C"/>
  <path d="M86 126C98 120 112 121 126 125C138 128 150 127 158 123C148 131 134 131 120 128C108 125 97 124 86 126Z" fill="#F4E6D3"/>
  <path d="M188 73C183 81 180 92 177 103C175 111 170 118 163 122C165 115 162 113 160 109C165 107 164 102 163 98C168 96 169 90 169 86C175 84 180 79 182 73Z" fill="#F4E6D3"/>
  <g class="noga noga--z" style="transform-origin:68px 108px"><path d="M55 97.1L54.1 99.1L53.1 101.8L52 104.9L50.8 108.1L49.6 111.3L48.4 114.2L47.3 116.6L46 118.7L44.3 121L42.3 123.3L40.2 125.5L38.2 127.5L36.4 129.3L35.1 130.6L40.9 139.4L42.5 138.8L44.7 138.1L47.5 137.1L50.6 135.9L53.9 134.6L57.3 133.1L60.7 131.4L64.1 129.5L67.5 127.4L70.9 125.2L74.2 123.1L77.1 121.3L79.4 119.9L81 118.9Z" fill="#B07F5C"/><g class="cevanica" style="transform-origin:38px 135px"><circle cx="38" cy="135" r="5.2" fill="#B07F5C"/><path d="M33.3 132.6L32.8 134L32 135.8L31 138L30 140.6L28.9 143.3L28 146.1L27.2 148.8L26.6 151.7L26.1 154.8L25.7 157.9L25.3 160.9L25 163.6L24.8 165.9L24.6 167.5L31.4 168.5L31.7 166.8L32 164.5L32.4 161.9L32.9 159L33.5 156.1L34.1 153.4L34.8 151.2L35.7 149.1L36.9 146.8L38.2 144.6L39.5 142.4L40.8 140.4L41.9 138.7L42.7 137.4Z" fill="#B07F5C"/><path d="M25.7 159.3L25.6 160.1L25.5 161.3L25.3 162.6L25.1 164.1L24.9 165.5L24.8 166.6L24.6 167.4L31.4 168.6L31.5 167.8L31.7 166.6L32 165.2L32.3 163.8L32.6 162.5L32.8 161.3L33 160.5Z" fill="#8E6347"/><path d="M24.3 167.4L31.7 168.6L32 177.8L21 176Z" fill="#45342A" stroke="#45342A" stroke-width="1.6" stroke-linejoin="round"/></g></g>
  <g class="noga noga--p" style="transform-origin:146px 112px"><path d="M137.1 122.8L138.9 123.6L141.5 124.9L144.7 126.5L148.3 128.3L152.1 130.1L156 131.9L159.9 133.4L163.7 134.6L167.6 135.6L171.4 136.3L174.9 136.9L178.1 137.4L180.6 137.7L182.4 138L185.6 128L183.8 127.1L181.3 126.1L178.5 124.8L175.6 123.4L172.7 121.9L170.1 120.2L168.1 118.6L166.3 116.6L164.2 114.1L162.1 111.2L160 108.3L158.1 105.5L156.3 103L154.9 101.2Z" fill="#B07F5C"/><g class="cevanica" style="transform-origin:184px 133px"><circle cx="184" cy="133" r="5.2" fill="#B07F5C"/><path d="M179.6 135.9L180.6 137.1L181.9 138.7L183.4 140.5L184.9 142.4L186.3 144.3L187.4 146.2L188.1 147.9L188.5 149.8L188.6 152.3L188.5 155.1L188.3 157.9L188 160.6L187.7 162.9L187.6 164.7L194.4 165.3L194.6 163.8L195 161.5L195.4 158.8L195.8 155.7L196.1 152.5L196.2 149.3L195.9 146.1L195.1 143.1L194 140.3L192.6 137.6L191.3 135.1L190 133L189 131.3L188.4 130.1Z" fill="#B07F5C"/><path d="M187.8 156.7L187.8 157.5L187.7 158.7L187.7 160L187.7 161.5L187.6 162.8L187.6 164L187.6 164.8L194.4 165.2L194.5 164.4L194.6 163.2L194.7 161.9L194.8 160.4L194.9 159.1L195 157.9L195.1 157.1Z" fill="#8E6347"/><path d="M187.2 164.8L194.8 165.2L196.1 174.3L184.9 173.7Z" fill="#45342A" stroke="#45342A" stroke-width="1.6" stroke-linejoin="round"/></g></g>
  <path d="M88 87.5C101 91 116 91 128 86C133 97 134 107 132 116C118 122 102 121 88 116C85 106 85 96 88 87.5Z" fill="#B4523F"/>
  <path d="M88 112C102 118 118 118 132 112" stroke="#E3BF74" stroke-width="3.4" fill="none"/>
  <path d="M109 95l2.3 4.7 5.2.7-3.8 3.6.9 5.1-4.6-2.4-4.6 2.4.9-5.1-3.8-3.6 5.2-.7Z" fill="#E3BF74"/>
  <path d="M150 72C156 86 168 92 181 87" stroke="#B4523F" stroke-width="7" fill="none" stroke-linecap="round"/>
  <circle cx="157" cy="84" r="3.9" fill="#E3BF74"/>
  <circle cx="168" cy="91" r="3.9" fill="#E3BF74"/>
  <circle cx="179" cy="90" r="3.9" fill="#E3BF74"/>
  <path d="M168 46C156 47 146 40 143 31C154 29 166 34 173 42Z" fill="#8E6347"/><path d="M166 43C158 43 152 39 149 34C156 34 163 37 168 41Z" fill="#E9BFA8"/>
  <path d="M180.8 35.9L179.9 34.7L178.6 33.2L177.2 31.4L175.7 29.5L174.2 27.5L172.9 25.5L171.9 23.6L171 21.6L170.1 19.5L169.3 17.4L168.6 15.3L168.2 13.2L167.9 11.2L167.9 9.3L168.2 7.3L168.7 5.1L169.5 2.9L170.4 0.7L171.5 -1.5L172.8 -3.6L174 -5.5L175.4 -7.3L177.1 -9.2L179.1 -11L181.2 -12.8L183.1 -14.4L184.7 -15.8L185.9 -16.8A1.5 1.5 0 0 0 184.1 -19.2L182.8 -18.3L181 -17.2L178.9 -15.8L176.5 -14.3L174.2 -12.5L171.9 -10.6L170 -8.5L168.4 -6.4L166.9 -4.1L165.6 -1.7L164.4 0.8L163.3 3.4L162.6 6.1L162.1 8.7L162 11.4L162.2 14.1L162.7 16.7L163.4 19.3L164.3 21.8L165.2 24.1L166.1 26.4L167.3 28.7L168.7 31.1L170.3 33.4L171.8 35.6L173.2 37.4L174.4 39L175.2 40.1ZM169.8 24.7L170.6 23.8L171.7 22.5L172.9 21L174.2 19.5L175.6 18L176.9 16.7L178.1 15.8L179.3 15.1L180.9 14.4L182.6 13.8L184.3 13.3L185.9 12.9L187.2 12.6L188.3 12.3A1.3 1.3 0 0 0 187.7 9.7L186.7 9.9L185.3 10L183.6 10.2L181.8 10.4L179.8 10.8L177.8 11.4L175.9 12.2L174.2 13.3L172.5 14.8L170.8 16.3L169.3 17.9L168 19.3L167 20.5L166.2 21.3ZM166.5 7L165.4 6.3L164 5.4L162.5 4.4L160.8 3.3L159.2 2.1L157.8 0.9L156.7 -0.2L155.9 -1.5L155.1 -3.1L154.3 -5L153.7 -6.9L153.1 -8.7L152.6 -10.2L152.3 -11.3A1.3 1.3 0 0 0 149.7 -10.7L150 -9.5L150.2 -8L150.6 -6.1L151 -4L151.5 -1.8L152.3 0.3L153.3 2.2L154.6 3.9L156.3 5.5L158 7L159.7 8.3L161.3 9.4L162.6 10.3L163.5 11ZM170.8 -4.2L170.2 -5.1L169.2 -6.4L168.2 -7.8L167.1 -9.3L166.1 -10.8L165.3 -12.2L164.7 -13.4L164.5 -14.6L164.4 -16L164.5 -17.6L164.7 -19.1L164.9 -20.6L165.1 -21.9L165.2 -22.8A1.2 1.2 0 0 0 162.8 -23.2L162.6 -22.3L162.3 -21.2L161.9 -19.7L161.5 -18L161.2 -16.3L161.1 -14.4L161.3 -12.6L161.8 -10.7L162.7 -8.9L163.7 -7.1L164.8 -5.4L165.8 -3.9L166.6 -2.7L167.2 -1.8Z" fill="#A98660"/>
  <path d="M198 57C205 53 213 54 218 58C224 64 221 73 212 73C204 74 197 73 192 72C190 66 192 60 198 57Z" fill="#F4E6D3"/>
  <ellipse cx="218" cy="60.5" rx="5" ry="4.2" fill="#45342A"/>
  <path d="M203 67.5Q209 70 214 67" stroke="#45342A" stroke-width="1.7" fill="none" stroke-linecap="round"/>
  <ellipse cx="190" cy="52" rx="4.3" ry="5.4" fill="#2F241D"/><circle cx="191.7" cy="49.8" r="1.7" fill="#fff"/>
  <circle cx="189" cy="63" r="4" fill="#E59A86" opacity=".55"/>
"""


def _irvas(x, y, klasa=""):
    return '<g transform="translate(%s %s) scale(.7)"><g class="irvas%s">%s</g></g>' % (x, y, klasa, _IRVAS)


_SANKE = """
<svg class="praznik__sanke" viewBox="0 0 520 170" aria-hidden="true" focusable="false">
  <!-- uzde -->
  <path d="M108 92Q170 116 284 101M284 101Q360 122 466 90" stroke="#8A4233" stroke-width="2.4" fill="none" stroke-linecap="round"/>
  <!-- džak sa poklonima -->
  <rect x="24" y="52" width="24" height="26" rx="3" fill="#7F9077" transform="rotate(-12 36 65)"/>
  <path d="M36 51 34 78" stroke="#FAF7F2" stroke-width="4"/>
  <path d="M28 70C6 74 4 112 24 120H54C68 108 66 80 46 70Z" fill="#9A6E50"/>
  <path d="M28 71Q37 78 47 71" stroke="#E3BF74" stroke-width="4.5" fill="none" stroke-linecap="round"/>
  <!-- Deda Mraz u sankama -->
  <path d="M58 68C46 84 44 100 46 116H108C108 96 102 76 90 68Z" fill="#B4523F"/>
  <path d="M88 78Q104 88 108 92" stroke="#A34835" stroke-width="13" fill="none" stroke-linecap="round"/>
  <circle cx="108" cy="92" r="7.5" fill="#6F8268"/>
  <g class="deda__ruka">
    <path d="M60 78Q42 70 38 50" stroke="#B4523F" stroke-width="13" fill="none" stroke-linecap="round"/>
    <path d="M32 51.5 44.5 48.5" stroke="#FAF7F2" stroke-width="5" stroke-linecap="round"/>
    <circle cx="37" cy="42" r="8.5" fill="#6F8268"/><circle cx="45" cy="44" r="4" fill="#6F8268"/>
  </g>
  <circle cx="75" cy="46" r="20" fill="#F1C9AB"/>
  <path d="M55 47C48 58 55 66 61 66C60 76 70 80 75 76C82 82 92 76 90 67C98 66 101 56 95 47C91 58 81 54 75 56C68 54 59 58 55 47Z" fill="#FFFDF9"/>
  <ellipse cx="68" cy="56" rx="9" ry="4.6" transform="rotate(-12 68 56)" fill="#fff"/>
  <ellipse cx="83" cy="56" rx="9" ry="4.6" transform="rotate(12 83 56)" fill="#fff"/>
  <circle cx="75.5" cy="50" r="4.8" fill="#DE9580"/>
  <path d="M64 43Q67 39 70 43M81 43Q84 39 87 43" stroke="#33281F" stroke-width="2.2" fill="none" stroke-linecap="round"/>
  <path d="M55 33C60 6 86 2 100 14C110 22 112 30 112 36L101 38C97 24 93 25 90 26L93 33Z" fill="#B4523F"/>
  <rect x="52" y="28" width="48" height="11" rx="5.5" fill="#FAF7F2"/>
  <circle cx="108" cy="41" r="7.5" fill="#FAF7F2"/>
  <!-- sanke -->
  <path d="M8 90C4 130 20 140 44 140H104C132 138 138 112 134 98C132 86 114 86 114 98C114 106 122 106 124 102C122 112 110 114 96 114H52C32 114 16 106 8 90Z" fill="#B4523F"/>
  <path d="M16 112Q28 126 52 126H104Q118 125 124 116" stroke="#E3BF74" stroke-width="4" fill="none" stroke-linecap="round"/>
  <path d="M14 150Q24 160 48 158H118Q148 155 142 130M44 140 40 158M100 140 104 158" stroke="#B9914C" stroke-width="5.5" fill="none" stroke-linecap="round"/>
  %s
  %s
</svg>
""" % (_irvas(165, 38), _irvas(347, 27, " irvas--2"))

_JELKA = """
<svg class="praznik__jelka" viewBox="0 0 200 300" aria-hidden="true" focusable="false">
  <defs><radialGradient id="sjaj-zuta"><stop offset="0" stop-color="#FFD465" stop-opacity=".95"/><stop offset=".35" stop-color="#FFD465" stop-opacity=".5"/><stop offset="1" stop-color="#FFD465" stop-opacity="0"/></radialGradient><radialGradient id="sjaj-crvena"><stop offset="0" stop-color="#FF7A5C" stop-opacity=".95"/><stop offset=".35" stop-color="#FF7A5C" stop-opacity=".5"/><stop offset="1" stop-color="#FF7A5C" stop-opacity="0"/></radialGradient><radialGradient id="sjaj-bela"><stop offset="0" stop-color="#FFF6D2" stop-opacity=".95"/><stop offset=".35" stop-color="#FFF6D2" stop-opacity=".5"/><stop offset="1" stop-color="#FFF6D2" stop-opacity="0"/></radialGradient><radialGradient id="sjaj-plava"><stop offset="0" stop-color="#A6E1F2" stop-opacity=".95"/><stop offset=".35" stop-color="#A6E1F2" stop-opacity=".5"/><stop offset="1" stop-color="#A6E1F2" stop-opacity="0"/></radialGradient></defs>
  <ellipse cx="100" cy="286" rx="90" ry="9" fill="#443B34" opacity=".12"/>
  <rect x="87" y="240" width="26" height="42" rx="4" fill="#8A6248"/>
  <path d="M100 118C118 156 160 214 188 234C196 244 176 250 162 244C152 260 128 254 118 248C108 262 90 262 82 248C70 256 48 260 38 244C24 250 4 244 12 234C40 214 82 156 100 118Z" fill="#6F8268"/>
  <path d="M100 74C116 108 146 150 168 168C176 178 158 182 146 178C136 192 116 188 108 180C98 192 84 190 76 180C66 190 48 190 42 178C28 182 24 176 32 168C54 150 84 108 100 74Z" fill="#7F9077"/>
  <path d="M100 30C112 58 132 90 148 104C154 112 140 118 130 114C122 126 108 122 102 116C94 126 78 124 72 114C60 118 46 112 52 104C68 90 88 58 100 30Z" fill="#8C9A86"/>
  <path d="M70 102Q100 126 134 98M52 160Q102 196 150 148M30 224Q108 262 174 212" stroke="#4C5C47" stroke-width="1.8" fill="none" stroke-linecap="round"/>
  <circle class="zvezda-sjaj" cx="100" cy="29" r="40" fill="url(#sjaj-zuta)"/>
  <path d="M100 6 107 22 125 23 111 35 116 52 100 43 84 52 89 35 75 23 93 22Z" fill="#E3BF74" stroke="#E3BF74" stroke-width="3" stroke-linejoin="round"/>
  <!-- kugle -->
  <circle cx="98" cy="80" r="6" fill="#B4523F"/><circle cx="117" cy="126" r="5" fill="#E3BF74"/>
  <circle cx="78" cy="146" r="6" fill="#E3BF74"/><circle cx="112" cy="152" r="6" fill="#B4523F"/>
  <circle cx="66" cy="212" r="6.5" fill="#B4523F"/><circle cx="103" cy="202" r="5.5" fill="#FAF7F2"/><circle cx="136" cy="204" r="6.5" fill="#E3BF74"/>
  <!-- lampice koje svetle -->
  <g class="praznik__lampice">
    <g class="lampica"><circle cx="76.0" cy="109.3" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="76.0" cy="109.3" r="3.4" fill="#FFDF8A"/></g>
    <g class="lampica"><circle cx="88.4" cy="114.7" r="13" fill="url(#sjaj-crvena)"/><circle class="sijalica" cx="88.4" cy="114.7" r="3.4" fill="#F0705A"/></g>
    <g class="lampica"><circle cx="101.0" cy="116.0" r="13" fill="url(#sjaj-bela)"/><circle class="sijalica" cx="101.0" cy="116.0" r="3.4" fill="#FFF9E6"/></g>
    <g class="lampica"><circle cx="114.0" cy="113.1" r="13" fill="url(#sjaj-plava)"/><circle class="sijalica" cx="114.0" cy="113.1" r="3.4" fill="#A9DCEA"/></g>
    <g class="lampica"><circle cx="127.2" cy="106.1" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="127.2" cy="106.1" r="3.4" fill="#FFDF8A"/></g>
    <g class="lampica"><circle cx="59.1" cy="167.7" r="13" fill="url(#sjaj-crvena)"/><circle class="sijalica" cx="59.1" cy="167.7" r="3.4" fill="#F0705A"/></g>
    <g class="lampica"><circle cx="73.3" cy="174.6" r="13" fill="url(#sjaj-bela)"/><circle class="sijalica" cx="73.3" cy="174.6" r="3.4" fill="#FFF9E6"/></g>
    <g class="lampica"><circle cx="87.5" cy="178.0" r="13" fill="url(#sjaj-plava)"/><circle class="sijalica" cx="87.5" cy="178.0" r="3.4" fill="#A9DCEA"/></g>
    <g class="lampica"><circle cx="101.5" cy="178.0" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="101.5" cy="178.0" r="3.4" fill="#FFDF8A"/></g>
    <g class="lampica"><circle cx="115.5" cy="174.6" r="13" fill="url(#sjaj-crvena)"/><circle class="sijalica" cx="115.5" cy="174.6" r="3.4" fill="#F0705A"/></g>
    <g class="lampica"><circle cx="129.3" cy="167.7" r="13" fill="url(#sjaj-bela)"/><circle class="sijalica" cx="129.3" cy="167.7" r="3.4" fill="#FFF9E6"/></g>
    <g class="lampica"><circle cx="143.1" cy="157.4" r="13" fill="url(#sjaj-plava)"/><circle class="sijalica" cx="143.1" cy="157.4" r="3.4" fill="#A9DCEA"/></g>
    <g class="lampica"><circle cx="38.6" cy="231.0" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="38.6" cy="231.0" r="3.4" fill="#FFDF8A"/></g>
    <g class="lampica"><circle cx="55.7" cy="237.2" r="13" fill="url(#sjaj-crvena)"/><circle class="sijalica" cx="55.7" cy="237.2" r="3.4" fill="#F0705A"/></g>
    <g class="lampica"><circle cx="72.4" cy="241.3" r="13" fill="url(#sjaj-bela)"/><circle class="sijalica" cx="72.4" cy="241.3" r="3.4" fill="#FFF9E6"/></g>
    <g class="lampica"><circle cx="88.9" cy="243.2" r="13" fill="url(#sjaj-plava)"/><circle class="sijalica" cx="88.9" cy="243.2" r="3.4" fill="#A9DCEA"/></g>
    <g class="lampica"><circle cx="105.0" cy="243.0" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="105.0" cy="243.0" r="3.4" fill="#FFDF8A"/></g>
    <g class="lampica"><circle cx="120.9" cy="240.6" r="13" fill="url(#sjaj-crvena)"/><circle class="sijalica" cx="120.9" cy="240.6" r="3.4" fill="#F0705A"/></g>
    <g class="lampica"><circle cx="136.4" cy="236.0" r="13" fill="url(#sjaj-bela)"/><circle class="sijalica" cx="136.4" cy="236.0" r="3.4" fill="#FFF9E6"/></g>
    <g class="lampica"><circle cx="151.7" cy="229.2" r="13" fill="url(#sjaj-plava)"/><circle class="sijalica" cx="151.7" cy="229.2" r="3.4" fill="#A9DCEA"/></g>
    <g class="lampica"><circle cx="166.6" cy="220.3" r="13" fill="url(#sjaj-zuta)"/><circle class="sijalica" cx="166.6" cy="220.3" r="3.4" fill="#FFDF8A"/></g>
  </g>
  <!-- pokloni -->
  <rect x="22" y="252" width="42" height="33" rx="3" fill="#B4523F"/><path d="M43 252V285M22 264H64" stroke="#FAF7F2" stroke-width="5"/>
  <path d="M43 252C32 240 26 250 43 252C60 250 54 240 43 252Z" fill="none" stroke="#FAF7F2" stroke-width="3"/>
  <rect x="128" y="260" width="48" height="26" rx="3" fill="#E3BF74"/><path d="M152 260V286" stroke="#6F8268" stroke-width="6"/>
</svg>
"""

HTML = ""
if UKLJUCENO:
    HTML = ('  <!-- praznični ukrasi (praznici.py) -->\n  <div class="praznik" aria-hidden="true">'
            + _SANKE + _JELKA + '</div>\n')
