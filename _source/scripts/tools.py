"""Markup for the free tools. The static preview inlines this; the WordPress
theme serves it through the [vf_tool id="..."] shortcode (inc/tools/<id>.html)."""

FTC_HEAVY = '21.3'  # c/L, heavy vehicles on public roads, from 3 August 2026 (ATO)


def fuel_levy():
    def num(id_, label, value, unit, hint='', step='0.1', minv='0', extra='', pre=False):
        unit_html = f'<span class="tf-unit">{unit}</span>'
        inp = f'<input id="{id_}" name="{id_}" type="number" inputmode="decimal" step="{step}" min="{minv}" value="{value}"{extra}>'
        return (f'<div class="tf"><label for="{id_}">{label}</label>'
                f'<div class="tf-in{" tf-pre" if pre else ""}">' + (unit_html + inp if pre else inp + unit_html) + '</div>'
                + (f'<p class="tf-hint" id="{id_}-hint">{hint}</p>' if hint else '') + '</div>')
    return f'''<div class="tool tool-levy" id="fuel-levy-tool" data-tool="fuel-levy">
<form class="tool-form" novalidate onsubmit="return false">
<fieldset class="tool-set"><legend>How do you want to work it out?</legend>
<div class="seg">
<label><input type="radio" name="fl-method" value="use" checked><span><b>Fuel use</b><small>Easiest. Uses your truck's fuel use and your rate.</small></span></label>
<label><input type="radio" name="fl-method" value="share"><span><b>Fuel share</b><small>Uses the share of your rate that is fuel.</small></span></label>
</div></fieldset>
<fieldset class="tool-set"><legend>Fuel prices</legend>
<div class="tf-pair">{num('fl-base', 'Base fuel price', '180.0', 'c/L', 'The price your rates were set at.')}
{num('fl-now', 'Current fuel price', '229.8', 'c/L', 'From the same source.')}</div>
<p class="tf-hint tf-hint-wide">Use one source for both prices, for example <a href="https://aip.com.au/pricing/terminal-gate-prices/" target="_blank" rel="noopener">AIP terminal gate prices</a>.</p>
</fieldset>
<fieldset class="tool-set" data-method="use"><legend>Your truck and rate</legend>
<div class="tf-pair">{num('fl-kmpl', 'Fuel use', '3.7', 'km/L', '', '0.1', '0.1')}
<div class="tf"><label for="fl-basis">Your rate is charged</label><select id="fl-basis"><option value="hour">Per hour</option><option value="km">Per km</option></select></div></div>
<p class="tf-hint tf-hint-wide" id="fl-kmpl-note"></p>
<div class="tf-pair" data-basis="hour">{num('fl-hr', 'Hourly rate', '90', '$', '', '0.01', '0', '', True)}{num('fl-hours', 'Hours in a typical shift', '8', 'h', '', '0.5', '0.5')}</div>
<div data-basis="hour">{num('fl-shiftkm', 'Km in a typical shift', '160', 'km', 'Used to turn the hourly rate into a rate per km.', '1', '1')}</div>
<div data-basis="km" hidden>{num('fl-perkm', 'Rate per km', '4.50', '$', '', '0.01', '0', '', True)}</div>
</fieldset>
<fieldset class="tool-set" data-method="share" hidden><legend>Your rate</legend>
<div class="tf-pair">{num('fl-share', 'Fuel share of the rate', '30', '%', 'From your own costs.', '1', '0', ' max="100"')}
{num('fl-rate', 'Charge to check', '1000', '$', 'To see the levy in dollars.', '1', '0', '', True)}</div>
</fieldset>
<fieldset class="tool-set">
<legend>Net fuel cost <span class="opt">optional</span></legend>
<label class="tf-check"><input id="fl-net" type="checkbox"> Work it out on net fuel cost (take out GST and fuel tax credits)</label>
<div class="tf-net" hidden><p class="tf-hint" data-method="use">With the fuel use method only GST changes the answer, because the fuel tax credit is the same at both prices.</p>
<div data-method="share" hidden>{num('fl-ftc', 'Fuel tax credit rate', FTC_HEAVY, 'c/L', 'Heavy vehicles on public roads from 3 August 2026. Check the current rate with the ATO.')}</div></div>
</fieldset>
<fieldset class="tool-set" data-method="share" hidden>
<legend>Trip check <span class="opt">optional</span></legend>
<div class="tf-pair">{num('fl-km', 'Trip distance', '', 'km', '', '1')}{num('fl-use', 'Fuel use', '', 'L/100 km', '', '0.1')}</div>
</fieldset>
</form>
<div class="tool-out" aria-live="polite">
<p class="out-label">Fuel levy</p>
<p class="out-big" id="fl-levy">0.0%</p>
<p class="out-line" id="fl-dollars"></p>
<dl class="out-list">
<div><dt>Price change</dt><dd id="fl-change"></dd></div>
<div class="out-use"><dt>Extra fuel cost</dt><dd id="fl-extra"></dd></div>
<div><dt>How it's worked out</dt><dd id="fl-formula"></dd></div>
<div class="out-use"><dt>Fuel share of your rate at the base price</dt><dd id="fl-eqshare"></dd></div>
<div class="out-trip" hidden><dt>Trip check</dt><dd id="fl-trip"></dd></div>
</dl>
<p class="out-note">A guide only. Your agreement decides how the levy is set and applied.</p>
<div class="out-actions"><button class="btn btn-line btn-sm" type="button" id="fl-copy">Copy result</button><button class="btn btn-line btn-sm" type="button" id="fl-table-btn" aria-expanded="false" aria-controls="fl-table">Make a levy table</button><button class="btn btn-line btn-sm" type="button" id="fl-reset">Reset</button></div>
</div>
<div class="levy-table" id="fl-table" hidden>
<div class="levy-brand"><img src="{{ASSET}}/vertex-freight-logo.png" width="720" height="264" alt=""><span>Vertex Freight, Newcastle NSW<br>0448 305 167 | info@vertexfreight.com.au | vertexfreight.com.au</span></div>
<div class="levy-head"><div><h3>Weekly fuel levy table</h3><p>Find this week's fuel price in the left column and use the levy beside it. Each levy is worked out at the middle of its price band.</p></div>
<div class="levy-opts"><label for="fl-step">Price bands</label><select id="fl-step"><option value="5">Every 5 c/L</option><option value="10" selected>Every 10 c/L</option></select>
<button class="btn btn-line btn-sm" type="button" id="fl-table-copy">Copy for Excel</button><button class="btn btn-line btn-sm" type="button" id="fl-table-print">Print</button></div></div>
<p class="levy-basis" id="fl-table-basis"></p>
<div class="scroll"><table><thead><tr><th>Fuel price (c/L)</th><th>Fuel levy</th></tr></thead><tbody id="fl-table-body"></tbody></table></div>
</div>
</div>'''


def load_planner():
    return '''<div class="tool tool-lp" id="load-planner" data-tool="load-planner">
<div class="lp-grid">
<div class="lp-side">
<section class="lp-panel" aria-labelledby="lp-truck-h"><h2 id="lp-truck-h">1. Choose the truck</h2>
<div class="tf"><label for="lp-truck">Truck or trailer</label><select id="lp-truck"></select></div>
<div class="lp-dims" id="lp-dims"></div>
<div class="tf"><label for="lp-payload">Payload limit <span class="opt">optional</span></label><div class="tf-in"><input id="lp-payload" type="number" inputmode="numeric" min="0" step="100" placeholder="From your truck's specs"><span class="tf-unit">kg</span></div></div>
</section>
<section class="lp-panel" aria-labelledby="lp-add-h"><h2 id="lp-add-h">2. Add pallets or items</h2>
<form class="lp-add" id="lp-add" novalidate>
<div class="tf"><label for="lp-type">Type</label><select id="lp-type">
<option value="aus">Australian pallet, loaded (1200 x 1200 mm)</option>
<option value="ausbase">Australian pallet base only (1165 x 1165 mm)</option>
<option value="euro">Euro pallet (1200 x 800 mm)</option>
<option value="custom">Custom size</option></select></div>
<div class="tf-pair"><div class="tf"><label for="lp-l">Length</label><div class="tf-in"><input id="lp-l" type="number" inputmode="numeric" min="50" step="1" value="1200"><span class="tf-unit">mm</span></div></div>
<div class="tf"><label for="lp-w">Width</label><div class="tf-in"><input id="lp-w" type="number" inputmode="numeric" min="50" step="1" value="1200"><span class="tf-unit">mm</span></div></div></div>
<div class="tf-pair"><div class="tf"><label for="lp-kg">Weight each</label><div class="tf-in"><input id="lp-kg" type="number" inputmode="numeric" min="0" step="1" placeholder="0"><span class="tf-unit">kg</span></div></div>
<div class="tf"><label for="lp-qty">How many</label><input id="lp-qty" type="number" inputmode="numeric" min="1" max="100" step="1" value="1"></div></div>
<div class="tf"><label for="lp-ref">Reference <span class="opt">optional</span></label><input id="lp-ref" type="text" maxlength="40" placeholder="e.g. order number or customer"></div>
<button class="btn btn-primary btn-block" type="submit">Add to the list</button>
<p class="lp-err" id="lp-add-err" role="alert"></p>
</form>
</section>
<section class="lp-panel" aria-labelledby="lp-items-h"><div class="lp-panel-head"><h2 id="lp-items-h">3. Your items</h2><button class="lp-link" type="button" id="lp-clear-items">Remove all</button></div>
<p class="lp-empty" id="lp-items-empty">No items yet. Add your pallets or freight above.</p>
<ol class="lp-items" id="lp-items"></ol>
</section>
</div>
<div class="lp-main">
<div class="lp-toolbar">
<button class="btn btn-primary btn-sm" type="button" id="lp-auto">Auto-arrange</button>
<button class="btn btn-line btn-sm" type="button" id="lp-unload">Take all off</button>
<label class="lp-toggle"><input type="checkbox" id="lp-order"> Show loading order</label>
</div>
<div class="lp-stats" id="lp-stats"></div>
<div class="lp-stage" id="lp-stage"><svg id="lp-svg" role="application" aria-label="Load plan. Select an item, then use the arrow keys to move it and R to rotate it."></svg></div>
<div class="lp-selected" id="lp-selected" hidden></div>
<div class="lp-tray" id="lp-tray" hidden><h3>Not on the truck</h3><p class="small">Tap an item to place it in the first free space, or use Auto-arrange.</p><ul id="lp-tray-list"></ul></div>
<div class="lp-actions">
<button class="btn btn-line btn-sm" type="button" id="lp-share">Copy share link</button>
<button class="btn btn-line btn-sm" type="button" id="lp-print">Print or save PDF</button>
<a class="btn btn-primary btn-sm" id="lp-quote" href="[[contact]]">Get a quote for this load</a>
</div>
<p class="lp-msg" id="lp-msg" role="status" aria-live="polite"></p>
<p class="out-note">A planning guide only. It works on floor space and total weight. It does not check stacking, axle weights or load restraint. Always follow the NHVR <a href="https://www.nhvr.gov.au/load-restraint-guide" target="_blank" rel="noopener">Load Restraint Guide</a> and your truck's limits.</p>
</div>
</div>
<div class="lp-print-head" aria-hidden="true">
<img src="{ASSET}/vertex-freight-logo.png" width="720" height="264" alt="">
<div class="lp-print-co"><strong>Vertex Freight</strong><span>Transport and logistics, Newcastle NSW</span><span>0448 305 167</span><span>info@vertexfreight.com.au</span><span>vertexfreight.com.au</span></div>
</div>
<div class="lp-print-list" id="lp-print-list"></div>
</div>'''


TOOLS = {'fuel-levy': fuel_levy, 'load-planner': load_planner}
