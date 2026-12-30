"""Erzeugt symbole.js aus dem npm-Paket @mdi/svg.
Aufruf: python3 symbole_bauen.py <entpacktes Paket> <symbole.js>   (braucht: pip install fonttools)"""
import json, re, sys
from pathlib import Path
from fontTools.pens.boundsPen import BoundsPen
from fontTools.svgLib.path import parse_path
KAT = {
'Licht': 'lightbulb-on-outline=Licht an|lightbulb-outline=Licht Lampe|lightbulb-off-outline=Licht aus|lightbulb-group-outline=Lichtgruppe|lightbulb-multiple-outline=Alle Lichter|lightbulb-night-outline=Nachtlicht|lightbulb-auto-outline=Licht Automatik|lightbulb-spot=Spot Strahler|ceiling-light-outline=Deckenlampe|ceiling-light-multiple-outline=Deckenlampen|light-recessed=Einbauspot|floor-lamp-outline=Stehlampe|floor-lamp-torchiere-outline=Deckenfluter|lamp-outline=Tischlampe|desk-lamp=Schreibtischlampe|wall-sconce-outline=Wandlampe|wall-sconce-flat-outline=Wandlampe flach|chandelier=Kronleuchter|vanity-light=Spiegellampe|led-strip-variant=LED-Streifen|string-lights=Lichterkette|light-flood-down=Fluter unten|light-flood-up=Fluter oben|outdoor-lamp=Außenlampe|post-lamp=Laterne|coach-lamp=Außenleuchte|brightness-5=Hell|brightness-6=Dimmen|candle=Kerze',
'Strom und Technik': 'power-plug-outline=Stecker|power-plug-off-outline=Stecker aus|power-socket-de=Steckdose|power=Ein Aus|power-on=Ein|power-off=Aus|power-standby=Standby|flash-outline=Strom|light-switch=Schalter|battery-outline=Batterie|ev-station=Ladestation Auto|solar-power-variant-outline=Solar Photovoltaik|wifi=WLAN|router-wireless=Router|server=Server|printer-outline=Drucker|laptop=Laptop|robot-vacuum=Saugroboter|motion-sensor=Bewegungsmelder|timer-outline=Timer|clock-outline=Uhr Zeit|cog-outline=Einstellungen|autorenew=Automatik',
'Rollladen und Fenster': 'window-shutter=Rollladen zu|window-shutter-open=Rollladen auf|window-shutter-auto=Rollladen Automatik|blinds-horizontal=Jalousie|blinds-horizontal-closed=Jalousie zu|blinds=Rollo|blinds-open=Rollo offen|roller-shade=Rollo auf|roller-shade-closed=Rollo zu|curtains=Vorhang|curtains-closed=Vorhang zu|window-closed-variant=Fenster zu|window-open-variant=Fenster auf|storefront-outline=Markise|umbrella-beach-outline=Sonnenschirm|arrow-up=Auf Hoch|arrow-down=Ab Runter|stop=Stopp|chevron-up=Hoch|chevron-down=Runter|chevron-double-up=Ganz hoch|chevron-double-down=Ganz runter|arrow-up-down=Auf und ab',
'Klima und Wasser': 'radiator=Heizung|radiator-off=Heizung aus|heating-coil=Fußbodenheizung|heat-wave=Wärme|fire=Feuer|fireplace=Kamin|thermometer=Temperatur|thermostat=Thermostat|snowflake=Kühlen Klima|air-conditioner=Klimaanlage|fan=Lüfter|fan-off=Lüfter aus|ceiling-fan=Deckenventilator|air-filter=Lüftung Filter|heat-pump-outline=Wärmepumpe|water-outline=Wasser|water-percent=Feuchte|water-boiler=Warmwasser Boiler|water-pump=Zirkulation Pumpe|faucet=Wasserhahn|hot-tub=Sauna Whirlpool|weather-windy=Wind',
'Räume und Möbel': 'home-outline=Haus|sofa-outline=Wohnzimmer Sofa|sofa-single-outline=Sessel|bed-outline=Schlafzimmer Bett|bed-double-outline=Doppelbett|bed-king-outline=Bett|bunk-bed-outline=Etagenbett|baby-carriage=Kinderwagen|teddy-bear=Kinderzimmer Teddy|toy-brick-outline=Spielzimmer|silverware-fork-knife=Essen Esszimmer|pot-steam-outline=Küche kochen|countertop-outline=Küche Arbeitsplatte|stove=Herd|toaster-oven=Backofen|fridge-outline=Kühlschrank|dishwasher=Spülmaschine|coffee-maker-outline=Kaffeemaschine|coffee-outline=Kaffee|table-furniture=Tisch|chair-rolling=Büro Stuhl|desk=Schreibtisch|bookshelf=Bücherregal|wardrobe-outline=Schrank Ankleide|hanger=Garderobe|shower-head=Dusche|bathtub-outline=Bad Badewanne|toilet=WC Toilette|mirror=Spiegel|washing-machine=Waschmaschine|tumble-dryer=Trockner|stairs=Treppe|stairs-up=Treppe hoch|stairs-down=Treppe runter Keller|home-roof=Dachboden|dumbbell=Fitness|hammer-wrench=Werkstatt',
'Tür und Sicherheit': 'door=Tür|door-open=Tür offen|door-closed-lock=Tür abgeschlossen|door-sliding=Schiebetür|doorbell=Türklingel|doorbell-video=Video-Türklingel|bell-outline=Klingel|bell-off-outline=Klingel aus|key-variant=Schlüssel|lock-outline=Abschließen|lock-open-variant-outline=Aufschließen|garage-variant=Garage|garage-open-variant=Garage offen|gate=Tor|gate-open=Tor offen|cctv=Kamera|shield-home-outline=Alarmanlage|alarm-light-outline=Alarm|smoke-detector-variant=Rauchmelder|alert-outline=Achtung|eye-outline=Sehen Anwesenheit|home-import-outline=Kommen|home-export-outline=Gehen Haus verlassen|exit-run=Ausgang|phone-outline=Telefon',
'Garten und Draußen': 'flower-outline=Garten Blume|tree-outline=Baum|pine-tree=Tanne Weihnachten|grass=Rasen|sprinkler-variant=Bewässerung|sprinkler=Sprenger|watering-can-outline=Gießkanne|fountain=Brunnen|pool=Pool|grill-outline=Grill|balcony=Balkon|fence=Zaun|greenhouse=Gewächshaus|robot-mower-outline=Mähroboter|car-outline=Auto|bicycle=Fahrrad|trash-can-outline=Müll|white-balance-sunny=Sonne Tag|weather-night=Nacht Mond|weather-sunset-up=Sonnenaufgang|weather-sunset-down=Sonnenuntergang|weather-pouring=Regen|weather-partly-cloudy=Wetter',
'Medien': 'television=Fernseher|projector=Beamer|projector-screen-outline=Leinwand|speaker=Lautsprecher|speaker-wireless=Funklautsprecher|radio=Radio|music=Musik|volume-high=Lauter|volume-medium=Leiser|volume-plus=Lauter plus|volume-minus=Leiser minus|volume-off=Stumm|play=Abspielen Play|pause=Pause|play-pause=Play Pause|skip-next=Nächster Titel|skip-previous=Voriger Titel|movie-open-outline=Film Kino|gamepad-variant-outline=Spielen|headphones=Kopfhörer|microphone-outline=Mikrofon|star-outline=Favorit Szene|heart-outline=Herz Lieblingsszene',
'Personen und Zeichen': 'account-outline=Person|account-group-outline=Gruppe Familie|human-male=Mann|human-female=Frau|human-male-child=Kind|baby-face-outline=Baby|dog=Hund|cat=Katze|walk=Gehen Anwesend|sleep=Schlafen|party-popper=Party|book-open-variant=Lesen|check=Haken OK|close=Kreuz Nein|plus=Plus|minus=Minus|arrow-left=Links|arrow-right=Rechts|circle-outline=Kreis|circle=Punkt|information-outline=Info|help=Frage|numeric-0=Null|numeric-1=Eins|numeric-2=Zwei|numeric-3=Drei|numeric-4=Vier|numeric-5=Fünf',
}
# Markensymbole, die bei MDI nicht als "Brand / Logo" markiert sind
MARKEN = re.compile(r'(.*bluetooth.*|ev-plug-tesla|microsoft.*|nintendo.*|pokeball|triforce|pac-man|space-invaders|death-star.*|deathly-hallows|usb)$')
paket, ziel = Path(sys.argv[1]), Path(sys.argv[2])
sym = {}
for m in json.loads((paket/'meta.json').read_text()):
    if m.get('deprecated') or 'Brand / Logo' in m['tags'] or MARKEN.match(m['name']): continue
    d = re.search(r' d="([^"]+)"', (paket/'svg'/(m['name']+'.svg')).read_text())[1]
    # pdf-lib zeichnet S direkt nach einem Bogen (A) falsch, daher als C ausschreiben
    d = re.sub(r'(A[^A-Za-z]*?)([\d.]+ [\d.]+)S(?=\d)', r'\1\2C\2 ', d)
    b = BoundsPen(None); parse_path(d, b)
    x0, y0, x1, y1 = b.bounds
    sym[m['name']] = [*(round(v, 2) for v in (x0, y0, x1-x0, y1-y0)), d, ' '.join(m['aliases'])]
kats, fehlt = [], []
for k, v in KAT.items():
    l = []
    for e in v.split('|'):
        n, de = e.split('=')
        (l.append([n, de]) if n in sym else fehlt.append(n))
    kats.append([k, l])
ziel.write_text('// Material Design Icons (pictogrammers.com), Apache 2.0. Verändert: in JS-Daten umgewandelt, Auswahl, einzelne Pfadbefehle umgeschrieben (werkzeug/symbole_bauen.py)\nconst DATA='
    + json.dumps({'cats': kats, 'glyphs': sym}, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(sym), 'Symbole,', sum(len(l) for _, l in kats), 'in Kategorien; unbekannt:', fehlt, ziel.stat().st_size//1024, 'KB')
