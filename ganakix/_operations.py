# GENERATED from the Ganakix OpenAPI file, openapi.public.v1.json
# (API 0.6.0, spec fe6c875212091c5b). Do not edit by hand: it is regenerated when the API changes.

"""Every route of the API, one method each. Client supplies _call."""

from typing import Any, Dict, Optional


class Operations:
    def _call(self, method: str, path: str, *, path_params: Optional[Dict[str, str]] = None,
              query: Optional[Dict[str, Any]] = None, body: Any = None,
              request_id: Optional[str] = None) -> Dict[str, Any]:
        raise NotImplementedError

    def ascendant(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /ascendant``, scope ``charts:read``."""
        return self._call("POST", "/ascendant", body=body, request_id=request_id)

    def ashtakavarga(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /ashtakavarga``, scope ``strength:read``."""
        return self._call("POST", "/ashtakavarga", body=body, request_id=request_id)

    def ashtakavarga_prastara(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /ashtakavarga-prastara``, scope ``strength:read``."""
        return self._call("POST", "/ashtakavarga-prastara", body=body, request_id=request_id)

    def bazi_animal_year(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The year that begins at the Lichun of `lichun_year`, its pillar and the twelve animals' rows; `animal` keeps that animal's row only. ``POST /bazi/animal-year``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/animal-year", body=body, request_id=request_id)

    def bazi_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The pillars, stems and branches, the day master, element counts, relations and luck pillars, read on the birth's local clock in true solar time. ``POST /bazi/chart``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/chart", body=body, request_id=request_id)

    def bazi_day(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The day's pillar, its hours with the noble helper's marked, and tomorrow's day pillar with the chart's pillars it clashes with. ``POST /bazi/day``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/day", body=body, request_id=request_id)

    def bazi_lunar_calendar(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The lunar New Year that falls in the civil `year`, and each lunar month that holds a day of it: its lunar year's stem and branch, its number, whether it is a leap month, its first day (China Standard Time) and its length in days. ``POST /bazi/lunar-calendar``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/lunar-calendar", body=body, request_id=request_id)

    def bazi_match(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each side's day master and the relations between the two charts' pillars. ``POST /bazi/match``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/match", body=body, request_id=request_id)

    def bazi_months(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The month pillars of the Chinese year that holds `at`, each with its relations to the chart. ``POST /bazi/months``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/months", body=body, request_id=request_id)

    def bazi_now(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The year, month, day and hour pillars of the moment `at` (default the moment of the request), with their relations to the chart. ``POST /bazi/now``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/now", body=body, request_id=request_id)

    def bazi_solar_terms(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The 24 terms whose instant falls in the civil `year` on the clock of `timezone`, in time order. ``POST /bazi/solar-terms``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/solar-terms", body=body, request_id=request_id)

    def bazi_year(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Chinese year that holds `at` and its pillar's relations to the chart's pillars. ``POST /bazi/year``, scope ``bazi:read``."""
        return self._call("POST", "/bazi/year", body=body, request_id=request_id)

    def bhava_bala(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each house's strength in virupas and rupas, by its method; `notes` are codes. ``POST /bhava-bala``, scope ``strength:read``."""
        return self._call("POST", "/bhava-bala", body=body, request_id=request_id)

    def bhava_chalit(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The twelve bhavas by Sripati's midpoints, each with its sign and the grahas it holds. ``POST /bhava-chalit``, scope ``charts:read``."""
        return self._call("POST", "/bhava-chalit", body=body, request_id=request_id)

    def bhava_spans(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each house's span, its sign and occupants, and the grahas that sit in another house by the Chalit. ``POST /bhava-spans``, scope ``charts:read``."""
        return self._call("POST", "/bhava-spans", body=body, request_id=request_id)

    def birth_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /birth-chart``, scope ``charts:read``."""
        return self._call("POST", "/birth-chart", body=body, request_id=request_id)

    def catalog(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The routes of this version with their methods and credit prices. ``GET /catalog``, scope ``meta:read``."""
        return self._call("GET", "/catalog", request_id=request_id)

    def chart_overlays(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """For each sign, its Argala lines and whether a reverse Argala applies; and the Pachakadi roles, by their ids. ``POST /chart-overlays``, scope ``charts:read``."""
        return self._call("POST", "/chart-overlays", body=body, request_id=request_id)

    def compatibility(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The eight kootas of two births, each with its score and the total out of 36, read from both Moons. ``POST /compatibility``, scope ``compatibility:read``."""
        return self._call("POST", "/compatibility", body=body, request_id=request_id)

    def dasha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /dasha``, scope ``dasha:read``."""
        return self._call("POST", "/dasha", body=body, request_id=request_id)

    def dasha_system(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Mahadashas of the dasha named by `system`, from birth: lord or sign, years, start and end; `applies` is false where the system's own condition is not met. ``POST /dasha-system``, scope ``dasha:read``."""
        return self._call("POST", "/dasha-system", body=body, request_id=request_id)

    def day_range(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each day from `from` for `days` days at the place, read for each birth. ``POST /day-range``, scope ``panchanga:read``."""
        return self._call("POST", "/day-range", body=body, request_id=request_id)

    def day_timings(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each period of `date` (today without one) at the place, with its start and end on the place's clock. ``POST /day-timings``, scope ``panchanga:read``."""
        return self._call("POST", "/day-timings", body=body, request_id=request_id)

    def degree_search(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The moments in `days` days from `from` when `graha` reaches `degree`, on the reader's clock. ``POST /degree-search``, scope ``transit:read``."""
        return self._call("POST", "/degree-search", body=body, request_id=request_id)

    def divisional_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /divisional-chart``, scope ``charts:read``."""
        return self._call("POST", "/divisional-chart", body=body, request_id=request_id)

    def eclipses(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The next or previous eclipse, or every eclipse within a window, with its type, its greatest instant and its magnitudes. ``POST /eclipses``, scope ``panchanga:read``."""
        return self._call("POST", "/eclipses", body=body, request_id=request_id)

    def feedback(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Store one rating of a route, with optional text, for the key's account. ``POST /feedback``, scope ``meta:read``."""
        return self._call("POST", "/feedback", body=body, request_id=request_id)

    def fine_vargas(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Lagna and the nine grahas in each of the finer vargas, by sign. ``POST /fine-vargas``, scope ``charts:read``."""
        return self._call("POST", "/fine-vargas", body=body, request_id=request_id)

    def ghatak_favorable(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Ghatak table row for the natal Moon sign, and the favourable signs with their lords and days. ``POST /ghatak-favorable``, scope ``charts:read``."""
        return self._call("POST", "/ghatak-favorable", body=body, request_id=request_id)

    def hellenistic_lots_calculate(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each requested Lot's longitude and sign under the ruleset, reversed by sect where the ruleset says so. ``POST /hellenistic/lots/calculate``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/lots/calculate", body=body, request_id=request_id)

    def hellenistic_profections_annual(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The profected sign and its lord, the lord of the year, for the year of life the target instant falls in. ``POST /hellenistic/profections/annual``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/profections/annual", body=body, request_id=request_id)

    def hellenistic_profections_timeline(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """One profected sign and lord of the year per year of life, from `start_age` to `end_age`. ``POST /hellenistic/profections/timeline``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/profections/timeline", body=body, request_id=request_id)

    def hellenistic_reading(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Sect, lots, the annual profection and zodiacal releasing at `at` (each technique on request), on the whole-sign chart. ``POST /hellenistic/reading``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/reading", body=body, request_id=request_id)

    def hellenistic_relationship(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The birth's and the partner's whole-sign charts, sect and lots, side by side. ``POST /hellenistic/relationship``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/relationship", body=body, request_id=request_id)

    def hellenistic_rulesets(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each ruleset id the Hellenistic routes take, shipped, reserved or rejected. ``GET /hellenistic/rulesets``, scope ``hellenistic:read``."""
        return self._call("GET", "/hellenistic/rulesets", request_id=request_id)

    def hellenistic_sect(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The chart's sect and the sect light. ``POST /hellenistic/sect``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/sect", body=body, request_id=request_id)

    def hellenistic_zodiacal_releasing_active(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The period at each level, down to `through_level`, that the target instant falls in, released from the Lot asked. ``POST /hellenistic/zodiacal-releasing/active``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/zodiacal-releasing/active", body=body, request_id=request_id)

    def hellenistic_zodiacal_releasing_timeline(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The periods down to `through_level` from `start_days` to `end_days` after birth, released from the Lot asked, at most `max_periods` of them. ``POST /hellenistic/zodiacal-releasing/timeline``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/zodiacal-releasing/timeline", body=body, request_id=request_id)

    def horary(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The KP horary (prashna) chart for a number from the querent, cast for the moment and place asked. ``POST /horary``, scope ``kp:read``."""
        return self._call("POST", "/horary", body=body, request_id=request_id)

    def houses(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /houses``, scope ``charts:read``."""
        return self._call("POST", "/houses", body=body, request_id=request_id)

    def indu_lagna(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Indu Lagna's sign and lord, with the Lagna's and the Moon's signs and the ninth signs it is counted from. ``POST /indu-lagna``, scope ``charts:read``."""
        return self._call("POST", "/indu-lagna", body=body, request_id=request_id)

    def ishta_devata(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Karakamsha and the twelfth from it, and the graha the Ishta devata is read from, by their ids. ``POST /ishta-devata``, scope ``jaimini:read``."""
        return self._call("POST", "/ishta-devata", body=body, request_id=request_id)

    def ishta_kashta(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each graha's Ishta and Kashta phala in virupas, from its exaltation and Chesta rays. ``POST /ishta-kashta``, scope ``strength:read``."""
        return self._call("POST", "/ishta-kashta", body=body, request_id=request_id)

    def jaimini_points(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Varnada Lagna, each graha's pada and the Pranapada; the Pranapada is null when `birth_time_exact` is false. ``POST /jaimini-points``, scope ``jaimini:read``."""
        return self._call("POST", "/jaimini-points", body=body, request_id=request_id)

    def kaal_sarp(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """`present`, the rule it was read by, the direction, and Rahu's and Ketu's signs. ``POST /kaal-sarp``, scope ``yoga:read``."""
        return self._call("POST", "/kaal-sarp", body=body, request_id=request_id)

    def kalanala(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The chakra's places and the grahas in each on `date`, against the birth chart. ``POST /kalanala``, scope ``charts:read``."""
        return self._call("POST", "/kalanala", body=body, request_id=request_id)

    def kp(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Krishnamurti Paddhati chart of a birth: the cusps and planets with their star and sub lords. ``POST /kp``, scope ``kp:read``."""
        return self._call("POST", "/kp", body=body, request_id=request_id)

    def kp_dasha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The KP Vimshottari periods of a birth, from the Moon's position in the KP frame. ``POST /kp-dasha``, scope ``kp:read``."""
        return self._call("POST", "/kp-dasha", body=body, request_id=request_id)

    def kp_moment(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The ruling planets at the moment (now without one), by their ids. ``POST /kp-moment``, scope ``kp:read``."""
        return self._call("POST", "/kp-moment", body=body, request_id=request_id)

    def kp_node_signification(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The houses Rahu and Ketu signify by KP rules: their own placement, their star lord, their sign lord and the planets they conjoin or are aspected by. ``POST /kp-node-signification``, scope ``kp:read``."""
        return self._call("POST", "/kp-node-signification", body=body, request_id=request_id)

    def kp_position(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """For each sidereal longitude, its sign lord, star lord, sub lord and sub-sub lord. ``POST /kp-position``, scope ``kp:read``."""
        return self._call("POST", "/kp-position", body=body, request_id=request_id)

    def kp_transit(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each requested body's sidereal longitude at one instant with its KP sign, star, sub and sub-sub lords. ``POST /kp-transit``, scope ``kp:read``."""
        return self._call("POST", "/kp-transit", body=body, request_id=request_id)

    def lalkitab_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Lal Kitab chart (houses and planets). ``POST /lalkitab/chart``, scope ``lalkitab:read``."""
        return self._call("POST", "/lalkitab/chart", body=body, request_id=request_id)

    def lalkitab_chart_by_houses(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """A Lal Kitab chart from each of the nine planets placed by house. ``POST /lalkitab/chart-by-houses``, scope ``lalkitab:read``."""
        return self._call("POST", "/lalkitab/chart-by-houses", body=body, request_id=request_id)

    def lalkitab_varshphal(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Lal Kitab year chart (varshphal) for the year of life running on `at` (35-year cycle; Saturn at year 1). ``POST /lalkitab/varshphal``, scope ``lalkitab:read``."""
        return self._call("POST", "/lalkitab/varshphal", body=body, request_id=request_id)

    def location_autocomplete(self, q: Any, *, limit: Any = None, country: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Place suggestions as the user types, proxied to the private Location service. ``GET /location/autocomplete``, scope ``location:read``."""
        return self._call("GET", "/location/autocomplete", query={"q": q, "limit": limit, "country": country}, request_id=request_id)

    def location_places(self, place_id: Any, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The place an earlier answer's `id` names (`geonames:<digits>`, or the bare digits), proxied to the private Location service. ``GET /location/places``, scope ``location:read``."""
        return self._call("GET", "/location/places", query={"place_id": place_id}, request_id=request_id)

    def location_reverse(self, latitude: Any, longitude: Any, *, limit: Any = None, radius_m: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Coordinate to the nearest settlements, proxied to the private Location service; `distanceMeters` is to each settlement's centre, not to a street address. ``GET /location/reverse``, scope ``location:read``."""
        return self._call("GET", "/location/reverse", query={"latitude": latitude, "longitude": longitude, "limit": limit, "radius_m": radius_m}, request_id=request_id)

    def location_search(self, q: Any, *, limit: Any = None, country: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Forward place search, proxied to the private Location service. ``GET /location/search``, scope ``location:read``."""
        return self._call("GET", "/location/search", query={"q": q, "limit": limit, "country": country}, request_id=request_id)

    def location_timezone(self, latitude: Any, longitude: Any, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Coordinate to IANA zone, proxied to the private Location service. ``GET /location/timezone``, scope ``location:read``."""
        return self._call("GET", "/location/timezone", query={"latitude": latitude, "longitude": longitude}, request_id=request_id)

    def maitri_table(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each pair of grahas' relation, by their ids. ``POST /maitri-table``, scope ``charts:read``."""
        return self._call("POST", "/maitri-table", body=body, request_id=request_id)

    def manglik(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Whether Mars forms Mangal dosha in one chart, and the cancellation rules the chosen profile applies. ``POST /manglik``, scope ``compatibility:read``."""
        return self._call("POST", "/manglik", body=body, request_id=request_id)

    def moon_phases(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /moon-phases``, scope ``panchanga:read``."""
        return self._call("POST", "/moon-phases", body=body, request_id=request_id)

    def moon_sign_matching(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Koota facts that two Moon signs alone give. ``POST /moon-sign-matching``, scope ``compatibility:read``."""
        return self._call("POST", "/moon-sign-matching", body=body, request_id=request_id)

    def muhurta(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Rahu kalam, yamaganda, gulika kalam, abhijit, brahma, vijaya and nishita kala for the civil day of the instant at the place. ``POST /muhurta``, scope ``muhurta:read``."""
        return self._call("POST", "/muhurta", body=body, request_id=request_id)

    def muhurta_act_dates(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The dates in the next `days` days on which `act` is classically allowed at the place. ``POST /muhurta-act-dates``, scope ``muhurta:read``."""
        return self._call("POST", "/muhurta-act-dates", body=body, request_id=request_id)

    def muhurta_dates(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The dates and windows for `activity` from `from`, checked against the people the occasion names (bride and groom, householder, traveller or child). ``POST /muhurta-dates``, scope ``muhurta:read``."""
        return self._call("POST", "/muhurta-dates", body=body, request_id=request_id)

    def muhurta_search(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each occurrence of the named muhurta from the instant onward, within the window, at the place. ``POST /muhurta-search``, scope ``muhurta:read``."""
        return self._call("POST", "/muhurta-search", body=body, request_id=request_id)

    def nakshatra_matrix(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The chart's grahas by nakshatra, by their ids. ``POST /nakshatra-matrix``, scope ``charts:read``."""
        return self._call("POST", "/nakshatra-matrix", body=body, request_id=request_id)

    def name_matching(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Koota facts that the nakshatra padas of two names' first sounds give. ``POST /name-matching``, scope ``compatibility:read``."""
        return self._call("POST", "/name-matching", body=body, request_id=request_id)

    def name_read(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Exactly one of: the one sound it opens with, the sounds the table leaves open, or none. ``POST /name-read``, scope ``compatibility:read``."""
        return self._call("POST", "/name-read", body=body, request_id=request_id)

    def name_sounds(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The name sounds of the avakahada table, each with its nakshatra pada and sign. ``POST /name-sounds``, scope ``compatibility:read``."""
        return self._call("POST", "/name-sounds", body=body, request_id=request_id)

    def navatara(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The nine taras counted from the Moon's nakshatra, with the nakshatras in each, by their ids. ``POST /navatara``, scope ``charts:read``."""
        return self._call("POST", "/navatara", body=body, request_id=request_id)

    def next_sky_events(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """From `from` (today without one): the coming phases and the next eclipse visible at the place. ``POST /next-sky-events``, scope ``panchanga:read``."""
        return self._call("POST", "/next-sky-events", body=body, request_id=request_id)

    def numerology_compatibility(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Numerology compatibility facts of two people. ``POST /numerology/compatibility``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/compatibility", body=body, request_id=request_id)

    def numerology_core(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Core numbers (Chaldean by default, or Pythagorean). ``POST /numerology/core``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/core", body=body, request_id=request_id)

    def numerology_cycles(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Personal year, month and day cycles. ``POST /numerology/cycles``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/cycles", body=body, request_id=request_id)

    def numerology_everyday(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The number of a mobile, vehicle or house number. ``POST /numerology/everyday``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/everyday", body=body, request_id=request_id)

    def numerology_spellings(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Numbers of other spellings of a name. ``POST /numerology/spellings``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/spellings", body=body, request_id=request_id)

    def numerology_topic(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """One further topic's numbers, by id: birth_chart (Chaldean); life_stages, essence, name_in_depth or karmic_numbers (Pythagorean). ``POST /numerology/topic``, scope ``numerology:read``."""
        return self._call("POST", "/numerology/topic", body=body, request_id=request_id)

    def other_afflictions(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each check's convention, whether it is present and, for the Pitra dosha, its level. ``POST /other-afflictions``, scope ``yoga:read``."""
        return self._call("POST", "/other-afflictions", body=body, request_id=request_id)

    def panchanga(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Tithi, vara, nakshatra, yoga and karana at one UTC instant. ``POST /panchanga``, scope ``panchanga:read``."""
        return self._call("POST", "/panchanga", body=body, request_id=request_id)

    def panchanga_transitions(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The current tithi, vara, nakshatra, yoga and karana at the instant, and each change of them within the window, at the place. ``POST /panchanga-transitions``, scope ``panchanga:read``."""
        return self._call("POST", "/panchanga-transitions", body=body, request_id=request_id)

    def planetary_events(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The sign ingresses, retrograde and direct stations and conjunctions of one body within the window after the instant. ``POST /planetary-events``, scope ``transit:read``."""
        return self._call("POST", "/planetary-events", body=body, request_id=request_id)

    def planetary_positions(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Sidereal (True Lahiri) ecliptic longitudes at one UTC instant, for the requested bodies or a default nine. ``POST /planetary-positions``, scope ``charts:read``."""
        return self._call("POST", "/planetary-positions", body=body, request_id=request_id)

    def prashna(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The chart cast at `asked_at` at the place, and for the question's kind each verse's conditions, formed or not; never added up into a verdict. ``POST /prashna``, scope ``charts:read``."""
        return self._call("POST", "/prashna", body=body, request_id=request_id)

    def regional_calendars(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The day in each regional calendar at the moment (now without one). ``POST /regional-calendars``, scope ``panchanga:read``."""
        return self._call("POST", "/regional-calendars", body=body, request_id=request_id)

    def rise_set(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The next occurrence of each requested event kind after the instant, at the place, within the search window; an event that does not occur in the window says why. ``POST /rise-set``, scope ``panchanga:read``."""
        return self._call("POST", "/rise-set", body=body, request_id=request_id)

    def sade_sati(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Whether Saturn, at the instant asked, is in sade sati from the natal Moon: the phase, the natal Moon sign and Saturn's house from the Moon. ``POST /sade-sati``, scope ``transit:read``."""
        return self._call("POST", "/sade-sati", body=body, request_id=request_id)

    def sarvatobhadra_rulesets(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Sarvatobhadra chakra rulesets. ``GET /sarvatobhadra/rulesets``, scope ``sarvatobhadra:read``."""
        return self._call("GET", "/sarvatobhadra/rulesets", request_id=request_id)

    def saturn_transits(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Saturn's house from the natal Moon at the instant asked, and whether that is ashtama, kantaka or ardhashtama shani. ``POST /saturn-transits``, scope ``transit:read``."""
        return self._call("POST", "/saturn-transits", body=body, request_id=request_id)

    def shadbala(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /shadbala``, scope ``strength:read``."""
        return self._call("POST", "/shadbala", body=body, request_id=request_id)

    def solar_calendar(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Sun's sidereal sign as the solar month, the sankrantis within the window, the ayana and the ritu. ``POST /solar-calendar``, scope ``panchanga:read``."""
        return self._call("POST", "/solar-calendar", body=body, request_id=request_id)

    def status(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The calling key's prefix, plan, daily and monthly quotas, per-minute rate and burst. ``GET /status``, scope ``meta:read``."""
        return self._call("GET", "/status", request_id=request_id)

    def tajika_month_day(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The running Tajika month and day: each with its starts and ends on the birthplace's clock. ``POST /tajika-month-day``, scope ``charts:read``."""
        return self._call("POST", "/tajika-month-day", body=body, request_id=request_id)

    def tarot_birth_cards(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The cards of a birth date, by name. ``POST /tarot/birth-cards``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/birth-cards", body=body, request_id=request_id)

    def tarot_cards(self, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The 78 cards: ids and names. ``GET /tarot/cards``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/cards", query={"lang": lang}, request_id=request_id)

    def tarot_cards_card_id(self, card_id: str, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """One card: its id and name. ``GET /tarot/cards/{card_id}``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/cards/{card_id}", path_params={"card_id": card_id}, query={"lang": lang}, request_id=request_id)

    def tarot_daily(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """One card for a date (today, UTC, when none is sent), fixed by the date and, when sent, the developer's seed: the same date and seed give the same card to anyone. ``POST /tarot/daily``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/daily", body=body, request_id=request_id)

    def tarot_draw(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """A spread drawn at random: each position's card id and name, and whether it lies reversed. ``POST /tarot/draw``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/draw", body=body, request_id=request_id)

    def tarot_shuffle(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """count cards dealt from the 78 in order, each with whether it lies reversed. ``POST /tarot/shuffle``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/shuffle", body=body, request_id=request_id)

    def tarot_spreads(self, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The spreads: ids, and positions by number and key. ``GET /tarot/spreads``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/spreads", query={"lang": lang}, request_id=request_id)

    def tarot_week_cards(self, *, date: Any = None, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The week's card for each sign, by name. ``GET /tarot/week-cards``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/week-cards", query={"date": date, "lang": lang}, request_id=request_id)

    def ten_poruthams(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each of the ten Poruthams for the bride and the groom, from their Moon nakshatras. ``POST /ten-poruthams``, scope ``compatibility:read``."""
        return self._call("POST", "/ten-poruthams", body=body, request_id=request_id)

    def thousand_moons(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The day the thousandth Moon since birth is reached, on the place's clock. ``POST /thousand-moons``, scope ``panchanga:read``."""
        return self._call("POST", "/thousand-moons", body=body, request_id=request_id)

    def tithi_pravesha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The moment the Sun and Moon return to the birth tithi in `target_year` (the year running now without one), and its chart. ``POST /tithi-pravesha``, scope ``charts:read``."""
        return self._call("POST", "/tithi-pravesha", body=body, request_id=request_id)

    def transit(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The transiting planets at one instant, each with the house it occupies counted from the natal reference (the Moon by default) and its vedha. ``POST /transit``, scope ``transit:read``."""
        return self._call("POST", "/transit", body=body, request_id=request_id)

    def transit_calendar(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each change from `start` for `days` days, on the reader's clock, against the birth chart. ``POST /transit-calendar``, scope ``transit:read``."""
        return self._call("POST", "/transit-calendar", body=body, request_id=request_id)

    def transit_events(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The events of one planet's transit within a window, each with the sign entered, its house from the natal reference and the vedha that obstructs it. ``POST /transit-events``, scope ``transit:read``."""
        return self._call("POST", "/transit-events", body=body, request_id=request_id)

    def upagraha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Gulika's and Mandi's longitudes and signs, and whether the birth is by day. ``POST /upagraha``, scope ``charts:read``."""
        return self._call("POST", "/upagraha", body=body, request_id=request_id)

    def varshaphala(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The solar return of `target_year` (the year running now without one): its chart, Muntha and year lord; `matter_house` asks one life area. ``POST /varshaphala``, scope ``charts:read``."""
        return self._call("POST", "/varshaphala", body=body, request_id=request_id)

    def vastu_marma_rulesets(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Vastu marma rulesets. ``GET /vastu/marma/rulesets``, scope ``vastu:read``."""
        return self._call("GET", "/vastu/marma/rulesets", request_id=request_id)

    def vastu_rulesets(self, *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Vastu rulesets. ``GET /vastu/rulesets``, scope ``vastu:read``."""
        return self._call("GET", "/vastu/rulesets", request_id=request_id)

    def vimsopaka(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each graha's strength out of 20 in each scheme; `notes` are codes. ``POST /vimsopaka``, scope ``strength:read``."""
        return self._call("POST", "/vimsopaka", body=body, request_id=request_id)

    def vital_stars(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The six special nakshatras from the birth star with the grahas in each at noon on `date`, and the birth grahas in a pushkara degree. ``POST /vital-stars``, scope ``charts:read``."""
        return self._call("POST", "/vital-stars", body=body, request_id=request_id)

    def western_composite(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The midpoint composite chart (Townley) and its aspects. ``POST /western/composite``, scope ``western:read``."""
        return self._call("POST", "/western/composite", body=body, request_id=request_id)

    def western_davison(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The chart of the midpoint in time and place (Davison) and its aspects. ``POST /western/davison``, scope ``western:read``."""
        return self._call("POST", "/western/davison", body=body, request_id=request_id)

    def western_day(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Moon, Sun, Mercury, Venus and Mars across the birth chart on one local date. ``POST /western/day``, scope ``western:read``."""
        return self._call("POST", "/western/day", body=body, request_id=request_id)

    def western_good_days(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The windows in `days` days from `start` that the electional rules mark for the matter. ``POST /western/good-days``, scope ``western:read``."""
        return self._call("POST", "/western/good-days", body=body, request_id=request_id)

    def western_horary(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The horary chart for the moment and place, with the significators of the topic. ``POST /western/horary``, scope ``western:read``."""
        return self._call("POST", "/western/horary", body=body, request_id=request_id)

    def western_lunar_return(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The return chart of the Moon to its natal longitude after `from`, compared with the birth chart. ``POST /western/lunar-return``, scope ``western:read``."""
        return self._call("POST", "/western/lunar-return", body=body, request_id=request_id)

    def western_moon(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The Moon's phase, sign, void-of-course and next phases at the instant. ``POST /western/moon``, scope ``western:read``."""
        return self._call("POST", "/western/moon", body=body, request_id=request_id)

    def western_natal(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Planets, houses, angles, aspects, dignities and patterns of the birth chart, in the modern or the traditional layer. ``POST /western/natal``, scope ``western:read``."""
        return self._call("POST", "/western/natal", body=body, request_id=request_id)

    def western_periods(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The windows of the span that starts at `start`, across the birth chart. ``POST /western/periods``, scope ``western:read``."""
        return self._call("POST", "/western/periods", body=body, request_id=request_id)

    def western_progressed(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The secondary progressed chart (Leo) for `target_date` and its aspects to the birth chart. ``POST /western/progressed``, scope ``western:read``."""
        return self._call("POST", "/western/progressed", body=body, request_id=request_id)

    def western_sidereal(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The birth chart, or a solar or lunar return, in the sidereal zodiac (Fagan-Bradley); `chart` picks `natal` (the default), `solar_return` (with `year`) or `lunar_return` (with `from` and `from_timezone`). ``POST /western/sidereal``, scope ``western:read``."""
        return self._call("POST", "/western/sidereal", body=body, request_id=request_id)

    def western_sign_pair(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each sign's element, modality and traditional ruler, and the angle between the two signs (the same sign, sextile, square, trine, opposition or disjunct), in the tropical zodiac. ``POST /western/sign-pair``, scope ``western:read``."""
        return self._call("POST", "/western/sign-pair", body=body, request_id=request_id)

    def western_sky_now(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The planets' signs and motion at the instant. ``POST /western/sky-now``, scope ``western:read``."""
        return self._call("POST", "/western/sky-now", body=body, request_id=request_id)

    def western_sky_year(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The year from `start`: the eclipses and retrograde periods, placed in the birth chart's houses. ``POST /western/sky-year``, scope ``western:read``."""
        return self._call("POST", "/western/sky-year", body=body, request_id=request_id)

    def western_solar_return(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The return chart (Morin) of the Sun to its natal longitude in `year`, compared with the birth chart. ``POST /western/solar-return``, scope ``western:read``."""
        return self._call("POST", "/western/solar-return", body=body, request_id=request_id)

    def western_sun_sign(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The tropical sign the Sun stands in at `datetime_utc`, with the sign's element, modality and traditional ruler, the Sun's longitude, and the exact UTC instants of the Sun's ingress into this sign and into the next one (for a birth on a cusp day). ``POST /western/sun-sign``, scope ``western:read``."""
        return self._call("POST", "/western/sun-sign", body=body, request_id=request_id)

    def western_synastry(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each chart's aspects to the other (Leo's aspects and orbs) and each one's bodies in the other's houses. ``POST /western/synastry``, scope ``western:read``."""
        return self._call("POST", "/western/synastry", body=body, request_id=request_id)

    def western_transits(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The transit windows of 1 to 400 days from `start` to `end` across the birth chart. ``POST /western/transits``, scope ``western:read``."""
        return self._call("POST", "/western/transits", body=body, request_id=request_id)

    def yogas(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The yogas the engine evaluates for a birth chart. ``POST /yogas``, scope ``yoga:read``."""
        return self._call("POST", "/yogas", body=body, request_id=request_id)

    def yogini_dasha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The eight Yoginis' Mahadashas from birth: Yogini, lord, years, start and end, and the balance at birth. ``POST /yogini-dasha``, scope ``dasha:read``."""
        return self._call("POST", "/yogini-dasha", body=body, request_id=request_id)
