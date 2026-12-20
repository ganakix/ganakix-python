# GENERATED from the Ganakix OpenAPI file, openapi.public.v1.json
# (API 0.5.0, spec 800f3d304920136e). Do not edit by hand: it is regenerated when the API changes.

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

    def birth_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /birth-chart``, scope ``charts:read``."""
        return self._call("POST", "/birth-chart", body=body, request_id=request_id)

    def dasha(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /dasha``, scope ``dasha:read``."""
        return self._call("POST", "/dasha", body=body, request_id=request_id)

    def divisional_chart(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /divisional-chart``, scope ``charts:read``."""
        return self._call("POST", "/divisional-chart", body=body, request_id=request_id)

    def hellenistic_reading(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Sect, lots, the annual profection and zodiacal releasing at `at` (each technique on request), on the whole-sign chart. ``POST /hellenistic/reading``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/reading", body=body, request_id=request_id)

    def hellenistic_relationship(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The birth's and the partner's whole-sign charts, sect and lots, side by side. ``POST /hellenistic/relationship``, scope ``hellenistic:read``."""
        return self._call("POST", "/hellenistic/relationship", body=body, request_id=request_id)

    def houses(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /houses``, scope ``charts:read``."""
        return self._call("POST", "/houses", body=body, request_id=request_id)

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

    def moon_phases(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /moon-phases``, scope ``panchanga:read``."""
        return self._call("POST", "/moon-phases", body=body, request_id=request_id)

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

    def panchanga(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Tithi, vara, nakshatra, yoga and karana at one UTC instant. ``POST /panchanga``, scope ``panchanga:read``."""
        return self._call("POST", "/panchanga", body=body, request_id=request_id)

    def planetary_positions(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Sidereal (True Lahiri) ecliptic longitudes at one UTC instant, for the requested bodies or a default nine. ``POST /planetary-positions``, scope ``charts:read``."""
        return self._call("POST", "/planetary-positions", body=body, request_id=request_id)

    def shadbala(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """``POST /shadbala``, scope ``strength:read``."""
        return self._call("POST", "/shadbala", body=body, request_id=request_id)

    def tarot_birth_cards(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The cards of a birth date, by name. ``POST /tarot/birth-cards``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/birth-cards", body=body, request_id=request_id)

    def tarot_cards(self, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The 78 cards: ids and names. ``GET /tarot/cards``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/cards", query={"lang": lang}, request_id=request_id)

    def tarot_cards_card_id(self, card_id: str, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """One card: its id and name. ``GET /tarot/cards/{card_id}``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/cards/{card_id}", path_params={"card_id": card_id}, query={"lang": lang}, request_id=request_id)

    def tarot_draw(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """A spread drawn at random: each position's card id and name, and whether it lies reversed. ``POST /tarot/draw``, scope ``tarot:read``."""
        return self._call("POST", "/tarot/draw", body=body, request_id=request_id)

    def tarot_spreads(self, *, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The spreads: ids, and positions by number and key. ``GET /tarot/spreads``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/spreads", query={"lang": lang}, request_id=request_id)

    def tarot_week_cards(self, *, date: Any = None, lang: Any = None, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The week's card for each sign, by name. ``GET /tarot/week-cards``, scope ``tarot:read``."""
        return self._call("GET", "/tarot/week-cards", query={"date": date, "lang": lang}, request_id=request_id)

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

    def western_sky_now(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The planets' signs and motion at the instant. ``POST /western/sky-now``, scope ``western:read``."""
        return self._call("POST", "/western/sky-now", body=body, request_id=request_id)

    def western_sky_year(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The year from `start`: the eclipses and retrograde periods, placed in the birth chart's houses. ``POST /western/sky-year``, scope ``western:read``."""
        return self._call("POST", "/western/sky-year", body=body, request_id=request_id)

    def western_solar_return(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The return chart (Morin) of the Sun to its natal longitude in `year`, compared with the birth chart. ``POST /western/solar-return``, scope ``western:read``."""
        return self._call("POST", "/western/solar-return", body=body, request_id=request_id)

    def western_synastry(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """Each chart's aspects to the other (Leo's aspects and orbs) and each one's bodies in the other's houses. ``POST /western/synastry``, scope ``western:read``."""
        return self._call("POST", "/western/synastry", body=body, request_id=request_id)

    def western_transits(self, body: Dict[str, Any], *, request_id: Optional[str] = None) -> Dict[str, Any]:
        """The transit windows of 1 to 400 days from `start` to `end` across the birth chart. ``POST /western/transits``, scope ``western:read``."""
        return self._call("POST", "/western/transits", body=body, request_id=request_id)
