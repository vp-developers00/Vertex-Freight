<?php
/**
 * One-off content fix (1.2.6): redraws the B-double diagram already saved in pages,
 * with the shorter lead trailer and correct axle groups.
 *
 * @package Vertex_Freight
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}
return <<<'SVG'
<svg class="combo" viewBox="0 0 364 66" style="width:100.0%" role="img" aria-label="B-double combination, up to 26 metres: prime mover, shorter lead trailer and longer rear trailer"><rect x="0" y="63.5" width="364" height="1.5" fill="#c5d0dd"/><rect x="4" y="12" width="185" height="35" rx="2.5" fill="#5882B6"/><rect x="4" y="12" width="185" height="4" rx="2" fill="#6DA7EC"/><rect x="4" y="47" width="185" height="4" fill="#1f3149"/><circle cx="21" cy="57" r="6.5" fill="#17243a"/><circle cx="21" cy="57" r="2.4" fill="#c9d3df"/><circle cx="35" cy="57" r="6.5" fill="#17243a"/><circle cx="35" cy="57" r="2.4" fill="#c9d3df"/><circle cx="49" cy="57" r="6.5" fill="#17243a"/><circle cx="49" cy="57" r="2.4" fill="#c9d3df"/><rect x="150" y="47" width="156" height="4" fill="#1f3149"/><rect x="195" y="12" width="111" height="35" rx="2.5" fill="#5882B6"/><rect x="195" y="12" width="111" height="4" rx="2" fill="#6DA7EC"/><circle cx="157" cy="57" r="6.5" fill="#17243a"/><circle cx="157" cy="57" r="2.4" fill="#c9d3df"/><circle cx="171" cy="57" r="6.5" fill="#17243a"/><circle cx="171" cy="57" r="2.4" fill="#c9d3df"/><circle cx="185" cy="57" r="6.5" fill="#17243a"/><circle cx="185" cy="57" r="2.4" fill="#c9d3df"/><rect x="268" y="49" width="92" height="5" rx="1.5" fill="#1f3149"/><rect x="272" y="45" width="26" height="4" rx="1" fill="#415E80"/><rect x="308" y="14" width="22" height="36" rx="3" fill="#1f3149"/><path d="M330 50 V17 H345 L350 32 V50 Z" fill="#1f3149"/><path d="M333 21 H343 L347 31 H333 Z" fill="#6DA7EC"/><path d="M350 50 V33 H358 Q361 34 361 38 V50 Z" fill="#1f3149"/><circle cx="280" cy="57" r="6.5" fill="#17243a"/><circle cx="280" cy="57" r="2.4" fill="#c9d3df"/><circle cx="294" cy="57" r="6.5" fill="#17243a"/><circle cx="294" cy="57" r="2.4" fill="#c9d3df"/><circle cx="348" cy="57" r="6.5" fill="#17243a"/><circle cx="348" cy="57" r="2.4" fill="#c9d3df"/></svg>
SVG;
