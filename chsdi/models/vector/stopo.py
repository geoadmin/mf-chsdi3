from sqlalchemy import Column
from sqlalchemy.types import Numeric, Boolean, Integer, Float, Unicode, BigInteger, SmallInteger

from chsdi.models import register, bases
from chsdi.models.types import DateTimeChsdi
from chsdi.models.vector import Vector, Geometry2D


Base = bases['stopo']


class GeologieGeologische3dmodelle(Base, Vector):
    __tablename__ = 'geologische_3dmodelle'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologische3dmodelle.mako'
    __bodId__ = 'ch.swisstopo.geologie-geologische_3dmodelle'
    __returnedGeometry__ = 'the_geom_simplified'
    __extended_info__ = True
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    purpose = Column('purpose', Unicode)
    content = Column('content', Unicode)
    remarks = Column('remarks', Unicode)
    year_publication = Column('year_publication', Unicode)
    de_contracting_entity = Column('de_contracting_entity', Unicode)
    fr_contracting_entity = Column('fr_contracting_entity', Unicode)
    it_contracting_entity = Column('it_contracting_entity', Unicode)
    en_contracting_entity = Column('en_contracting_entity', Unicode)
    rm_contracting_entity = Column('rm_contracting_entity', Unicode)
    de_author = Column('de_author', Unicode)
    fr_author = Column('fr_author', Unicode)
    it_author = Column('it_author', Unicode)
    en_author = Column('en_author', Unicode)
    rm_author = Column('rm_author', Unicode)
    de_link_portal = Column('de_link_portal', Unicode)
    fr_link_portal = Column('fr_link_portal', Unicode)
    it_link_portal = Column('it_link_portal', Unicode)
    en_link_portal = Column('en_link_portal', Unicode)
    rm_link_portal = Column('rm_link_portal', Unicode)
    de_link_description = Column('de_link_description', Unicode)
    fr_link_description = Column('fr_link_description', Unicode)
    it_link_description = Column('it_link_description', Unicode)
    en_link_description = Column('en_link_description', Unicode)
    rm_link_description = Column('rm_link_description', Unicode)
    de_link_documentation = Column('de_link_documentation', Unicode)
    fr_link_documentation = Column('fr_link_documentation', Unicode)
    it_link_documentation = Column('it_link_documentation', Unicode)
    en_link_documentation = Column('en_link_documentation', Unicode)
    rm_link_documentation = Column('rm_link_documentation', Unicode)
    the_geom_simplified = Column('the_geom_simplified', Geometry2D)
    the_geom = Column(Geometry2D)

register(GeologieGeologische3dmodelle.__bodId__, GeologieGeologische3dmodelle)


class GeologieGeomorphologie(Base, Vector):
    __tablename__ = 'geomorphologie'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologie-geomorphologie.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomorphologie'
    __label__ = 'ads_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    ads_name = Column('ads_name', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeomorphologie.__bodId__, GeologieGeomorphologie)


class GeomolIsotherme:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    id = Column('bgdi_id', Integer, primary_key=True)
    objectid = Column('objectid', Integer)
    name = Column('name', Unicode)
    elev = Column('elev', Integer)
    the_geom = Column(Geometry2D)


class GeomolIsotherme60(Base, GeomolIsotherme, Vector):
    __tablename__ = 'geomol_isotherme_60_elev'
    __template__ = 'templates/htmlpopup/geomol_isotherme60.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-isotherme_60'

register(GeomolIsotherme60.__bodId__, GeomolIsotherme60)


class GeomolIsotherme100(Base, GeomolIsotherme, Vector):
    __tablename__ = 'geomol_isotherme_100_elev'
    __template__ = 'templates/htmlpopup/geomol_isotherme100.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-isotherme_100'

register(GeomolIsotherme100.__bodId__, GeomolIsotherme100)


class GeomolIsotherme150(Base, GeomolIsotherme, Vector):
    __tablename__ = 'geomol_isotherme_150_elev'
    __template__ = 'templates/htmlpopup/geomol_isotherme150.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-isotherme_150'

register(GeomolIsotherme150.__bodId__, GeomolIsotherme150)


class GeomolTempEingangdaten(Base, Vector):
    __tablename__ = 'geomol_temperaturmodell_eingangsdaten_pt'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geomol_temperaturmodell.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturmodell_eingangsdaten'
    __label__ = 'label'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    label = Column('label', Unicode)
    typ = Column('type', Unicode)
    country = Column('country', Unicode)
    canton = Column('canton', Unicode)
    x = Column('x', Integer)
    y = Column('y', Integer)
    the_geom = Column(Geometry2D)

register(GeomolTempEingangdaten.__bodId__, GeomolTempEingangdaten)


class GeomolTempTopRaster:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    __template__ = 'templates/htmlpopup/geomol_temperatur_top.mako'
    id = Column('bgdi_id', Integer, primary_key=True)
    pixel_value = Column('pixel_value', Float)
    the_geom = Column(Geometry2D)


class GeomolTempTopElev:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    id = Column('bgdi_id', Integer, primary_key=True)
    elev = Column('elev', Integer)
    the_geom = Column(Geometry2D)


class GeomolTempTopOmmRaster(Base, GeomolTempTopRaster, Vector):
    __tablename__ = 'geomol_temperatur_omm_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_omm'

register(GeomolTempTopOmmRaster.__bodId__, GeomolTempTopOmmRaster)


class GeomolTempTopOmmElev(Base, GeomolTempTopElev, Vector):
    __tablename__ = 'geomol_temperatur_omm_elev'
    __template__ = 'templates/htmlpopup/geomol_temperatur_omm_elev.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_omm'

register(GeomolTempTopOmmElev.__bodId__, GeomolTempTopOmmElev)


class GeomolTempTopOmalmRaster(Base, GeomolTempTopRaster, Vector):
    __tablename__ = 'geomol_temperatur_omalm_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_omalm'

register(GeomolTempTopOmalmRaster.__bodId__, GeomolTempTopOmalmRaster)


class GeomolTempTopOmalmElev(Base, GeomolTempTopElev, Vector):
    __tablename__ = 'geomol_temperatur_omalm_elev'
    __template__ = 'templates/htmlpopup/geomol_temperatur_omalm_elev.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_omalm'

register(GeomolTempTopOmalmElev.__bodId__, GeomolTempTopOmalmElev)


class GeomolTempTopMuschelkalkRaster(Base, GeomolTempTopRaster, Vector):
    __tablename__ = 'geomol_temperatur_muschelkalk_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_muschelkalk'

register(GeomolTempTopMuschelkalkRaster.__bodId__, GeomolTempTopMuschelkalkRaster)


class GeomolTempTopMuschelkalkElev(Base, GeomolTempTopElev, Vector):
    __tablename__ = 'geomol_temperatur_muschelkalk_elev'
    __template__ = 'templates/htmlpopup/geomol_temperatur_muschelkalk_elev.mako'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperatur_top_muschelkalk'

register(GeomolTempTopMuschelkalkElev.__bodId__, GeomolTempTopMuschelkalkElev)


class GeomolTempverteilung:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    __template__ = 'templates/htmlpopup/geomol_temperaturverteilung.mako'
    id = Column('bgdi_id', Integer, primary_key=True)
    pixel_value = Column('pixel_value', Float)
    the_geom = Column(Geometry2D)


class GeomolTempverteilung500(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_500_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_500'

register(GeomolTempverteilung500.__bodId__, GeomolTempverteilung500)


class GeomolTempverteilung1000(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_1000_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_1000'

register(GeomolTempverteilung1000.__bodId__, GeomolTempverteilung1000)


class GeomolTempverteilung1500(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_1500_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_1500'

register(GeomolTempverteilung1500.__bodId__, GeomolTempverteilung1500)


class GeomolTempverteilung2000(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_2000_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_2000'

register(GeomolTempverteilung2000.__bodId__, GeomolTempverteilung2000)


class GeomolTempverteilung3000(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_3000_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_3000'

register(GeomolTempverteilung3000.__bodId__, GeomolTempverteilung3000)


class GeomolTempverteilung4000(Base, GeomolTempverteilung, Vector):
    __tablename__ = 'geomol_temperaturverteilung_4000_raster'
    __bodId__ = 'ch.swisstopo.geologie-geomol-temperaturverteilung_4000'

register(GeomolTempverteilung4000.__bodId__, GeomolTempverteilung4000)


class DosisleistungTerrestrisch(Base, Vector):
    __tablename__ = 'dosisleistung_terrestrisch'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/dosisleistung_terrestrisch.mako'
    __bodId__ = 'ch.swisstopo.geologie-dosisleistung-terrestrisch'
    __label__ = 'contour'
    id = Column('bgdi_id', Integer, primary_key=True)
    contour = Column('contour', Numeric)
    the_geom = Column(Geometry2D)

register(DosisleistungTerrestrisch.__bodId__, DosisleistungTerrestrisch)


class SchneeRouten:
    __table_args__ = ({'schema': 'karto', 'autoload': False})
    __label__ = 'target_name'
    id = Column('route_uuid', Unicode, primary_key=True)
    target_name = Column('target_name', Unicode)
    target_altitude = Column('target_altitude', Integer)
    name = Column('name', Unicode)
    name_de = Column('name_de', Unicode)
    name_fr = Column('name_fr', Unicode)
    name_it = Column('name_it', Unicode)
    name_en = Column('name_en', Unicode)
    difficulty_de = Column('difficulty_de', Unicode)
    difficulty_fr = Column('difficulty_fr', Unicode)
    difficulty_it = Column('difficulty_it', Unicode)
    difficulty_en = Column('difficulty_en', Unicode)
    ascent_time_label = Column('ascent_time_label', Unicode)
    ascent_altitude = Column('ascent_altitude', Unicode)
    descent_altitude = Column('descent_altitude', Unicode)
    url_sac_de = Column('url_sac_de', Unicode)
    url_sac_fr = Column('url_sac_fr', Unicode)
    url_sac_it = Column('url_sac_it', Unicode)
    url_sac_en = Column('url_sac_en', Unicode)
    source_url = Column('source_url', Unicode)
    source_txt = Column('source_txt', Unicode)
    the_geom = Column(Geometry2D)


class SkiTouren(Base, SchneeRouten, Vector):
    __tablename__ = 'ski_routes'
    __template__ = 'templates/htmlpopup/karto_skitouren.mako'
    __bodId__ = 'ch.swisstopo-karto.skitouren'

register(SkiTouren.__bodId__, SkiTouren)


class SchneeSchuhRouten(Base, SchneeRouten, Vector):
    __tablename__ = 'snowshoe_routes'
    descent_time_label = Column('descent_time_label', Unicode)
    __template__ = 'templates/htmlpopup/karto_schneeschuhrouten.mako'
    __bodId__ = 'ch.swisstopo-karto.schneeschuhrouten'

register(SchneeSchuhRouten.__bodId__, SchneeSchuhRouten)


class Landesschwerenetz:
    __table_args__ = ({'schema': 'fida', 'autoload': False})
    __template__ = 'templates/htmlpopup/landesschwerenetz.mako'
    __bodId__ = 'ch.swisstopo.landesschwerenetz'
    __label__ = 'label_tt'
    id = Column('bgdi_id', Integer, primary_key=True)
    nr_lsn2004 = Column('nr_lsn2004', Unicode)
    name = Column('name', Unicode)
    label_tt = Column('label', Unicode)
    type = Column('type', Unicode)
    lat_etrs = Column('lat_etrs', Numeric)
    lon_etrs = Column('lon_etrs', Numeric)
    y_lv95 = Column('y_lv95', Numeric)
    x_lv95 = Column('x_lv95', Numeric)
    h_ln02 = Column('h_ln02', Numeric)
    gravity = Column('gravity', Numeric)
    rms = Column('rms', Numeric)
    vert_grad = Column('vertgrad', Numeric)
    link_hfp_title = Column('linkhfptit', Unicode)
    link_hfp_url = Column('link_hfp', Unicode)
    link_lfp_title = Column('linklfptit', Unicode)
    link_lfp_url = Column('link_lfp', Unicode)
    the_geom = Column(Geometry2D)


class LandesschwerenetzZoom1(Base, Landesschwerenetz, Vector):
    __tablename__ = 'landesschwerenetz'
    __minscale__ = 1
    __maxscale__ = 3000

register(Landesschwerenetz.__bodId__, LandesschwerenetzZoom1)


class LandesschwerenetzZoom2(Base, Landesschwerenetz, Vector):
    __tablename__ = 'landesschwerenetz_overview'
    __minscale__ = 3000

register(Landesschwerenetz.__bodId__, LandesschwerenetzZoom2)


class GravimetrischerAtlasMesspunkte(Base, Vector):
    __tablename__ = 'gravimetrisch_messpunkte'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/gravimetrischer_atlas_messpunkte.mako'
    __bodId__ = 'ch.swisstopo.geologie-gravimetrischer_atlas.messpunkte'
    __label__ = 'stationnam'
    id = Column('bgdi_id', Integer, primary_key=True)
    stationnam = Column('stationnam', Unicode)
    coordhor = Column('coordhor', Numeric)
    coordver = Column('coordver', Numeric)
    altitude = Column('altitude', Numeric)
    bouguerano = Column('bouguerano', Numeric)
    the_geom = Column(Geometry2D)

register(GravimetrischerAtlasMesspunkte.__bodId__, GravimetrischerAtlasMesspunkte)


class GeologieGeoevents:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologie_geoevents.mako'
    __bodId__ = 'ch.swisstopo.geologie-geowege'
    id = Column('post_id', Integer, primary_key=True)
    post_title = Column('post_title', Unicode)
    allgemein_leadtext = Column('allgemein_leadtext', Unicode)
    treffpunkt_gemeinde = Column('treffpunkt_gemeinde', Unicode)
    treffpunkt_kanton = Column('treffpunkt_kanton', Unicode)
    kontakt_firma = Column('kontakt_firma', Unicode)
    post_permalink = Column('post_permalink', Unicode)
    the_geom = Column(Geometry2D)


class GeologieGeoeventsDemnaechst(Base, Vector, GeologieGeoevents):
    __tablename__ = 'v_erlebnis_naechste'
    __bodId__ = 'ch.swisstopo.geologie-geoevents_demnaechst'

register(GeologieGeoeventsDemnaechst.__bodId__, GeologieGeoeventsDemnaechst)


class GeologieGeoeventsAnfrage(Base, Vector, GeologieGeoevents):
    __tablename__ = 'v_erlebnis_anfrage'
    __bodId__ = 'ch.swisstopo.geologie-geoevents_anfrage'

register(GeologieGeoeventsAnfrage.__bodId__, GeologieGeoeventsAnfrage)


class GeologieGeoeventsSites(Base, Vector, GeologieGeoevents):
    __tablename__ = 'geosites'
    __bodId__ = 'ch.swisstopo.geologie-geosites'
    __label__ = 'post_title'

register(GeologieGeoeventsSites.__bodId__, GeologieGeoeventsSites)


class GeologieGeowege(Base, Vector):
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __tablename__ = 'v_erlebnis_geowege_tracks'
    __template__ = 'templates/htmlpopup/geologie_geowege.mako'
    __bodId__ = 'ch.swisstopo.geologie-geowege'
    __label__ = 'post_title'
    id = Column('post_id', Integer, primary_key=True)
    post_title = Column('agg_post_title', Unicode)
    allgemein_leadtext = Column('agg_allgemein_leadtext', Unicode)
    treffpunkt_gemeinde = Column('agg_treffpunkt_gemeinde', Unicode)
    treffpunkt_kanton = Column('agg_treffpunkt_kanton', Unicode)
    kontakt_firma = Column('agg_kontakt_firma', Unicode)
    post_permalink = Column('agg_post_permalink', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeowege.__bodId__, GeologieGeowege)


class GeolGeneralkarteGGK200Meta(Base, Vector):
    __tablename__ = 'generalkarte_ggk200_meta'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/generalkarte_ggk200.metadata.mako'
    __bodId__ = 'ch.swisstopo.geologie-generalkarte-ggk200.metadata'
    __label__ = 'titel'
    id = Column('bgdi_id', Integer, primary_key=True)
    nr = Column('nr', Integer)
    titel = Column('titel', Unicode)
    jahr = Column('jahr', Integer)
    autor = Column('autor', Unicode)
    the_geom = Column(Geometry2D)

register(GeolGeneralkarteGGK200Meta.__bodId__, GeolGeneralkarteGGK200Meta)


class GeologischerAtlasMeta:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologischer_atlas_meta.mako'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    nummer = Column('nummer', Integer)
    name = Column('name', Unicode)
    massstab = Column('massstab', Unicode)
    ausgabejahr = Column('ausgabejahr', Integer)
    autoren = Column('autoren', Unicode)
    the_geom = Column(Geometry2D)


class GeologischerAtlasRasterMeta(Base, GeologischerAtlasMeta, Vector):
    __tablename__ = 'geologischer_atlas_raster_meta'
    __bodId__ = 'ch.swisstopo.geologie-geologischer_atlas.metadata'

register(GeologischerAtlasRasterMeta.__bodId__, GeologischerAtlasRasterMeta)


class GeolSpezialkartenMetadata:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/spezialkarten_meta.mako'
    __label__ = 'titel'
    id = Column('bgdi_id', Integer, primary_key=True)
    gsk_nr = Column('gsk_nr', Unicode)
    titel = Column('titel', Unicode)
    massstab = Column('massstab', Unicode)
    jahrgang = Column('jahrgang', Integer)
    autoren = Column('autoren', Unicode)
    the_geom = Column(Geometry2D)


class GeolSpezialkartenRasterMetadata(Base, GeolSpezialkartenMetadata, Vector):
    __tablename__ = 'spezialkarten_raster_meta'
    __bodId__ = 'ch.swisstopo.geologie-spezialkarten_schweiz.metadata'

register(GeolSpezialkartenRasterMetadata.__bodId__, GeolSpezialkartenRasterMetadata)


class GeolSpezialKartenVectorMeta(Base, GeolSpezialkartenMetadata, Vector):
    __tablename__ = 'spezialkarten_vector_meta'
    __bodId__ = 'ch.swisstopo.geologie-spezialkarten_schweiz_vector.metadata'

register(GeolSpezialKartenVectorMeta.__bodId__, GeolSpezialKartenVectorMeta)


class SwissboundariesBezirk(Base, Vector):
    __tablename__ = 'swissboundaries_bezirke'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swissboundaries_bezirk.mako'
    __bodId__ = 'ch.swisstopo.swissboundaries3d-bezirk-flaeche.fill'
    __label__ = 'name'
    id = Column('id', Integer, primary_key=True)
    name = Column('name', Unicode)
    flaeche = Column('flaeche', Numeric)
    the_geom = Column(Geometry2D)

register(SwissboundariesBezirk.__bodId__, SwissboundariesBezirk)


class SwissboundariesGemeinde(Base, Vector):
    __tablename__ = 'swissboundaries_gemeinden_hist_chsdi'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swissboundaries_gemeinde.mako'
    __bodId__ = 'ch.swisstopo.swissboundaries3d-gemeinde-flaeche.fill'
    __timeInstant__ = 'jahr'
    __label__ = 'gemname'
    id = Column('object_id', Unicode, primary_key=True)
    gde_hist_id = Column('gde_hist_id', Integer)
    gde_nr = Column('gde_nr', Integer)
    gemname = Column('gde_name', Unicode)
    jahr = Column('jahr', Integer)
    gemflaeche = Column('flaeche_ha', Float)
    perimeter = Column('perimeter', Float)
    kanton = Column('kanton', Unicode)
    objektart = Column('objektart', Integer)
    is_current_jahr = Column('is_current_jahr', Boolean)
    objektart_lookup = Column('objektart_lookup', Unicode)
    link_de = Column('link_de', Unicode)
    link_fr = Column('link_fr', Unicode)
    link_it = Column('link_it', Unicode)
    the_geom = Column(Geometry2D)

register(SwissboundariesGemeinde.__bodId__, SwissboundariesGemeinde)


class SwissboundariesKanton(Base, Vector):
    __tablename__ = 'swissboundaries_kantone'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swissboundaries_kanton.mako'
    __bodId__ = 'ch.swisstopo.swissboundaries3d-kanton-flaeche.fill'
    __label__ = 'name'
    id = Column('kantonsnr', Integer, primary_key=True)
    ak = Column('ak', Unicode)
    name = Column('name', Unicode)
    flaeche = Column('flaeche', Numeric)
    the_geom = Column(Geometry2D)

register(SwissboundariesKanton.__bodId__, SwissboundariesKanton)


class SwissBoundariesLand(Base, Vector):
    __tablename__ = 'swissboundaries_land'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __bodId__ = 'ch.swisstopo.swissboundaries3d-land-flaeche.fill'
    __template__ = 'templates/htmlpopup/swissboundaries_country.mako'
    __label__ = 'displayname'
    id = Column('icc', Unicode, primary_key=True)
    flaeche = Column('flaeche', Numeric)
    displayname = Column('displayname', Unicode)
    bez = Column('bez', Unicode)
    the_geom = Column(Geometry2D)

register(SwissBoundariesLand.__bodId__, SwissBoundariesLand)


class Vec200Terminal(Base, Vector):
    __tablename__ = 'vec200_terminal'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_terminal.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-oeffentliche-verkehr'
    __label__ = 'objval'
    id = Column('gtdboid', Unicode, primary_key=True)
    objval = Column('objval', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Terminal.__bodId__, Vec200Terminal)


class Vec200ShipKursschiff(Base, Vector):
    __tablename__ = 'v200_ship_kursschiff_linie_tooltip'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_ship_kursschiff_linie.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-oeffentliche-verkehr'
    __label__ = 'objval'
    id = Column('gtdboid', Unicode, primary_key=True)
    objval = Column('objval', Unicode)
    detn = Column('detn', Unicode)
    rsu = Column('rsu', Unicode)
    use = Column('use', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200ShipKursschiff.__bodId__, Vec200ShipKursschiff)


class Vec200Railway(Base, Vector):
    __tablename__ = 'vec200_railway'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_railway.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-oeffentliche-verkehr'
    __label__ = 'objval'
    id = Column('gtdboid', Unicode, primary_key=True)
    objval = Column('objval', Unicode)
    construct = Column('construct', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Railway.__bodId__, Vec200Railway)


class Vec200Trafficinfo(Base, Vector):
    __tablename__ = 'vec200_trafficinfo'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_trafficinfo.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-strassennetz'
    __label__ = 'objname'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname = Column('objname', Unicode)
    objval = Column('objval', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Trafficinfo.__bodId__, Vec200Trafficinfo)


class Vec200ShipAutofaehre(Base, Vector):
    __tablename__ = 'v200_ship_autofaehre_tooltip'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_ship_autofaehre.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-strassennetz'
    __label__ = 'detn'
    id = Column('gtdboid', Unicode, primary_key=True)
    use = Column('use', Unicode)
    rsu = Column('rsu', Unicode)
    detn = Column('detn', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200ShipAutofaehre.__bodId__, Vec200ShipAutofaehre)


class Vec200Road(Base, Vector):
    __tablename__ = 'vec200_road'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_road.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-strassennetz'
    __label__ = 'objval'
    id = Column('gtdboid', Unicode, primary_key=True)
    construct = Column('construct', Unicode)
    objval = Column('objval', Unicode)
    toll = Column('toll', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Road.__bodId__, Vec200Road)


class Vec200Ramp(Base, Vector):
    __tablename__ = 'vec200_ramp'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_ramp.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-strassennetz'
    __label__ = 'objval'
    id = Column('gtdboid', Unicode, primary_key=True)
    construct = Column('construct', Unicode)
    objval = Column('objval', Unicode)
    toll = Column('toll', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Ramp.__bodId__, Vec200Ramp)


class Vec200Customsoffice(Base, Vector):
    __tablename__ = 'vec200_customsoffice'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_customsoffice.mako'
    __bodId__ = 'ch.swisstopo.vec200-transportation-strassennetz'
    __label__ = 'objname'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname = Column('objname', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Customsoffice.__bodId__, Vec200Customsoffice)


class Vec200Protectedarea(Base, Vector):
    __tablename__ = 'vec200_protectedarea'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_protectedarea.mako'
    __bodId__ = 'ch.swisstopo.vec200-adminboundaries-protectedarea'
    __label__ = 'name'
    id = Column('gtdboid', Unicode, primary_key=True)
    name = Column('name', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Protectedarea.__bodId__, Vec200Protectedarea)


class Vec200Flowingwater(Base, Vector):
    __tablename__ = 'vec200_flowingwater'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_flowingwater.mako'
    __bodId__ = 'ch.swisstopo.vec200-hydrography'
    __label__ = 'name'
    id = Column('gtdboid', Unicode, primary_key=True)
    name = Column('name', Unicode)
    exs = Column('exs', Unicode)
    hoc = Column('hoc', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Flowingwater.__bodId__, Vec200Flowingwater)


class Vec200Stagnantwater(Base, Vector):
    __tablename__ = 'vec200_stagnantwater'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_stagnantwater.mako'
    __bodId__ = 'ch.swisstopo.vec200-hydrography'
    __label__ = 'name'
    id = Column('gtdboid', Unicode, primary_key=True)
    name = Column('name', Unicode)
    seesph = Column('seesph', Numeric)
    the_geom = Column(Geometry2D)

register(Vec200Stagnantwater.__bodId__, Vec200Stagnantwater)


class Vec200Landcover(Base, Vector):
    __tablename__ = 'vec200_landcover'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_landcover.mako'
    __bodId__ = 'ch.swisstopo.vec200-landcover'
    __label__ = 'objname1'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname1 = Column('objname1', Unicode)
    objval = Column('objval', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Landcover.__bodId__, Vec200Landcover)


class Vec200Builtupp(Base, Vector):
    __tablename__ = 'vec200_builtupp'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_builtupp.mako'
    __bodId__ = 'ch.swisstopo.vec200-miscellaneous'
    __label__ = 'objname'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname = Column('objname', Unicode)
    ppi = Column('ppi', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Builtupp.__bodId__, Vec200Builtupp)


class Vec200Poi(Base, Vector):
    __tablename__ = 'v200_poi_tooltip'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_poi.mako'
    __bodId__ = 'ch.swisstopo.vec200-miscellaneous'
    __label__ = 'objname'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname = Column('objname', Unicode)
    objval = Column('objval', Unicode)
    ppc = Column('ppc', Unicode)
    pro = Column('pro', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Poi.__bodId__, Vec200Poi)


class Vec200Supply(Base, Vector):
    __tablename__ = 'vec200_supply'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_supply.mako'
    __bodId__ = 'ch.swisstopo.vec200-miscellaneous'
    __label__ = 'fco'
    id = Column('gtdboid', Unicode, primary_key=True)
    fco = Column('fco', Unicode)
    loc = Column('loc', Unicode)
    pro = Column('pro', Unicode)
    the_geom = Column(Geometry2D)

register(Vec200Supply.__bodId__, Vec200Supply)


class Vec200Namedlocation(Base, Vector):
    __tablename__ = 'vec200_namedlocation'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec200_namedlocation.mako'
    __bodId__ = 'ch.swisstopo.vec200-names-namedlocation'
    # Composite labels coalesce(objname1,'')||' '||coalesce(objname2,'')
    __label__ = 'objname1'
    id = Column('gtdboid', Unicode, primary_key=True)
    objname1 = Column('objname1', Unicode)
    objname2 = Column('objname2', Unicode)
    altitude = Column('altitude', Integer)
    the_geom = Column(Geometry2D)

register(Vec200Namedlocation.__bodId__, Vec200Namedlocation)


class Vec25Anlagen(Base, Vector):
    __tablename__ = 'v25_anl_25_a'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec25_anlagen.mako'
    __bodId__ = 'ch.swisstopo.vec25-anlagen'
    __label__ = 'area'
    id = Column('objectid', Integer, primary_key=True)
    area = Column('area', Numeric)
    perimeter = Column('perimeter', Numeric)
    the_geom = Column(Geometry2D)

register(Vec25Anlagen.__bodId__, Vec25Anlagen)


class Vec25Gebaeude(Base, Vector):
    __tablename__ = 'v25_geb_25_a'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec25_gebaeude.mako'
    __bodId__ = 'ch.swisstopo.vec25-gebaeude'
    __label__ = 'area'
    id = Column('objectid', Integer, primary_key=True)
    area = Column('area', Numeric)
    perimeter = Column('perimeter', Numeric)
    the_geom = Column(Geometry2D)

register(Vec25Gebaeude.__bodId__, Vec25Gebaeude)


class Vec25Primaerflaechen(Base, Vector):
    __tablename__ = 'v25_pri25_a'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec25_primaerflaechen.mako'
    __bodId__ = 'ch.swisstopo.vec25-primaerflaechen'
    __label__ = 'area'
    id = Column('objectid', Integer, primary_key=True)
    area = Column('area', Numeric)
    perimeter = Column('perimeter', Numeric)
    the_geom = Column(Geometry2D)

register(Vec25Primaerflaechen.__bodId__, Vec25Primaerflaechen)


class Vec25Einzelobjekte(Base, Vector):
    __tablename__ = 'v25_eob_25_l'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec25_einzelobjekte.mako'
    __bodId__ = 'ch.swisstopo.vec25-einzelobjekte'
    __label__ = 'length'
    id = Column('objectid', Integer, primary_key=True)
    length = Column('length', Numeric)
    the_geom = Column(Geometry2D)

register(Vec25Einzelobjekte.__bodId__, Vec25Einzelobjekte)


class Vec25Heckenbaeume(Base, Vector):
    __tablename__ = 'v25_heb_25_l'
    __table_args__ = ({'autoload': False})
    __template__ = 'templates/htmlpopup/vec25_heckenbaeume.mako'
    __bodId__ = 'ch.swisstopo.vec25-heckenbaeume'
    __label__ = 'length'
    id = Column('objectid', Integer, primary_key=True)
    length = Column('length', Numeric)
    the_geom = Column(Geometry2D)

register(Vec25Heckenbaeume.__bodId__, Vec25Heckenbaeume)


class Dreiecksvermaschung(Base, Vector):
    __tablename__ = 'dreiecksvermaschung'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/dreiecksvermaschung.mako'
    __bodId__ = 'ch.swisstopo.dreiecksvermaschung'
    __label__ = 'nom'
    id = Column('bgdi_id', Integer, primary_key=True)
    nom = Column('nom', Unicode)
    num = Column('num', Unicode)
    type = Column('type', Unicode)
    the_geom = Column(Geometry2D)

register(Dreiecksvermaschung.__bodId__, Dreiecksvermaschung)

# Gridstands PK layers noscale and metadata


class GridstandTemplate:
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __label__ = 'lk_name'
    __template__ = 'templates/htmlpopup/gridstand.mako'
    id = Column('gid', BigInteger, primary_key=True)
    tileid = Column('tileid', Unicode)
    lk_name = Column('lk_name', Unicode)
    datenstand = Column('release', Integer)  # flightyear
    releasekey = Column('releasekey', Unicode)  # gdwh_releasekey
    the_geom = Column(Geometry2D)


class GridstandPermiterTemplate:
    __table_args__ = ({'autoload': False})
    id = Column('bgdi_id', Integer, primary_key=True)
    the_geom = Column(Geometry2D)


# PK 25


class GridstandPk25Meta(Base, GridstandTemplate, Vector):
    __bodId__ = 'ch.swisstopo.pixelkarte-pk25.metadata'
    __tablename__ = 'view_pk25_metadata'
    __timeInstant__ = 'year'
    year = Column('year', Unicode)


register(GridstandPk25Meta.__bodId__, GridstandPk25Meta)

# PK 50


class GridstandPk50Meta(Base, GridstandTemplate, Vector):
    __bodId__ = 'ch.swisstopo.pixelkarte-pk50.metadata'
    __tablename__ = 'view_pk50_metadata'
    __timeInstant__ = 'year'
    year = Column('year', Unicode)


register(GridstandPk50Meta.__bodId__, GridstandPk50Meta)

# PK 100


class GridstandPk100Meta(Base, GridstandTemplate, Vector):
    __bodId__ = 'ch.swisstopo.pixelkarte-pk100.metadata'
    __tablename__ = 'view_gridstand_datenhaltung_pk100_tilecache'

register(GridstandPk100Meta.__bodId__, GridstandPk100Meta)

# PK 200


class GridstandPk200Meta(Base, GridstandTemplate, Vector):
    __bodId__ = 'ch.swisstopo.pixelkarte-pk200.metadata'
    __tablename__ = 'view_gridstand_datenhaltung_pk200_tilecache'
    id = Column('kbnum', Unicode, primary_key=True)

register(GridstandPk200Meta.__bodId__, GridstandPk200Meta)


class GridstandSwissimageDop10(Base, Vector):
    __tablename__ = 'view_gridstand_datenhaltung_swissimage_dop10_tilecache'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __bodId__ = 'ch.swisstopo.images-swissimage-dop10.metadata'
    __template__ = 'templates/htmlpopup/swissimage_dop10.mako'
    __label__ = 'id'
    id = Column('tile_id', Unicode, primary_key=True)
    datenstand = Column('flightyear', Unicode)
    resolution = Column('resolution', Unicode)
    the_geom = Column(Geometry2D)

register(GridstandSwissimageDop10.__bodId__, GridstandSwissimageDop10)


class GridstandSwisssurface3d(Base, Vector):
    __tablename__ = 'view_gridstand_swisssurface3d'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __bodId__ = 'ch.swisstopo.swisssurface3d.metadata'
    __template__ = 'templates/htmlpopup/swisssurface3d.mako'
    __label__ = 'id'
    id = Column('tilekey', Unicode, primary_key=True)
    gpstime_min = Column('gpstime_min', Integer)
    gpstime_max = Column('gpstime_max', Integer)
    the_geom = Column(Geometry2D)

register(GridstandSwisssurface3d.__bodId__, GridstandSwisssurface3d)


class GridstandSwisssurface3dRaster(Base, Vector):
    __tablename__ = 'view_gridstand_swisssurface3d_raster_metadata'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __bodId__ = 'ch.swisstopo.swisssurface3d-raster.metadata'
    __template__ = 'templates/htmlpopup/swisssurface3d_raster.mako'
    __label__ = 'id'
    id = Column('tilekey', Unicode, primary_key=True)
    fly_y_min = Column('fly_y_min', Integer)
    fly_y_max = Column('fly_y_max', Integer)
    the_geom = Column(Geometry2D)

register(GridstandSwisssurface3dRaster.__bodId__, GridstandSwisssurface3dRaster)


class GeologischeKarteLine(Base, Vector):
    __tablename__ = 'geologische_karte_line'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologische_karte_line.mako'
    __bodId__ = 'ch.swisstopo.geologie-geologische_karte'
    # Translatable labels in fr
    __label__ = 'type_de'
    id = Column('fid', Integer, primary_key=True)
    gid = Column('id', Integer)
    type_de = Column('type_de', Unicode)
    type_fr = Column('type_fr', Unicode)
    the_geom = Column(Geometry2D)

register(GeologischeKarteLine.__bodId__, GeologischeKarteLine)


class GeologischeKartePlg(Base, Vector):
    __tablename__ = 'geologische_karte_plg'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologische_karte_plg.mako'
    __bodId__ = 'ch.swisstopo.geologie-geologische_karte'
    __label__ = 'leg_geol_d'
    id = Column('id', Integer, primary_key=True)
    leg_geol_d = Column('leg_geol_d', Unicode)
    leg_geol_f = Column('leg_geol_f', Unicode)
    the_geom = Column(Geometry2D)

register(GeologischeKartePlg.__bodId__, GeologischeKartePlg)


class GeologieMineralischeRohstoffe200(Base, Vector):
    __tablename__ = 'geotechnik_mineralische_rohstoffe200'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geotechnik_mineralische_rohstoffe200.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-mineralische_rohstoffe200'
    __label__ = 'area_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    legend = Column('legend', Unicode)
    area_name = Column('area_name', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieMineralischeRohstoffe200.__bodId__, GeologieMineralischeRohstoffe200)


class GeologieFelsoberflaecheHoehenModell(Base, Vector):
    __tablename__ = 'felsoberflaeche_hoehenmodell'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologie_felsoberflaeche_hoehenmodell.mako'
    __bodId__ = 'ch.swisstopo.geologie-felsoberflaeche_hoehenmodell'
    __label__ = 'height'
    id = Column('bgdi_id', Integer, primary_key=True)
    height = Column('height', Numeric)
    the_geom = Column(Geometry2D)

register(GeologieFelsoberflaecheHoehenModell.__bodId__, GeologieFelsoberflaecheHoehenModell)


class GeologieLockergesteinMaechtigkeitsModell(Base, Vector):
    __tablename__ = 'lockergestein_maechtigkeitsmodell'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologie_lockergestein_maechtigkeitsmodell.mako'
    __bodId__ = 'ch.swisstopo.geologie-lockergestein_maechtigkeitsmodell'
    __label__ = 'height'
    id = Column('bgdi_id', Integer, primary_key=True)
    height = Column('height', Numeric)
    the_geom = Column(Geometry2D)

register(GeologieLockergesteinMaechtigkeitsModell.__bodId__, GeologieLockergesteinMaechtigkeitsModell)


class GeologieBohrungenTiefer500(Base, Vector):
    __tablename__ = 'bohrungen_tiefer_500'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/bohrungen_tiefer_500.mako'
    __bodId__ = 'ch.swisstopo.geologie-bohrungen_tiefer_500'
    __label__ = 'name'
    __extended_info__ = True
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    td_m_md = Column('td_m_md', Unicode)
    td_m_tvd = Column('td_m_tvd', Unicode)
    fm_at_td = Column('fm_at_td', Unicode)
    purpose_de = Column('purpose_d', Unicode)
    purpose_fr = Column('purpose_f', Unicode)
    purpose_en = Column('purpose_e', Unicode)
    discover_de = Column('discover_d', Unicode)
    discover_fr = Column('discover_f', Unicode)
    discover_en = Column('discover_e', Unicode)
    status_de = Column('status_d', Unicode)
    status_fr = Column('status_f', Unicode)
    status_en = Column('status_e', Unicode)
    spud = Column('spud', Unicode)
    end = Column('end_', Unicode)
    temp = Column('temp', Unicode)
    swissgeol = Column('swissgeol', Unicode)
    easting = Column('easting', Unicode)
    northing = Column('northing', Unicode)
    zgl = Column('zgl', Unicode)
    ref_type_de = Column('ref_type_d', Unicode)
    ref_type_fr = Column('ref_type_f', Unicode)
    ref_type_en = Column('ref_type_e', Unicode)
    zref = Column('zref', Unicode)
    client = Column('client', Unicode)
    owner = Column('owner', Unicode)
    download = Column('download', Unicode)
    content = Column('content', Unicode)
    web_link = Column('web_link', Unicode)
    info_de = Column('info_d', Unicode)
    info_fr = Column('info_f', Unicode)
    info_en = Column('info_e', Unicode)
    canton = Column('canton', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieBohrungenTiefer500.__bodId__, GeologieBohrungenTiefer500)


class GeologieGeothermischePotenzialstudien(Base, Vector):
    __tablename__ = 'geothermische_potenzialstudien'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geothermische_potenzialstudien.mako'
    __bodId__ = 'ch.swisstopo.geologie-geothermische_potenzialstudien_regional'
    __label__ = 'kanton'
    __extended_info__ = True
    id = Column('bgdi_id', Integer, primary_key=True)
    land = Column('land', Unicode)
    kanton = Column('kanton', Unicode)
    nb_studien = Column('nb_studien', Integer)
    titel_de = Column('titel_de', Unicode)
    titel_fr = Column('titel_fr', Unicode)
    titel_en = Column('titel_en', Unicode)
    titel_it = Column('titel_it', Unicode)
    titel_rm = Column('titel_rm', Unicode)
    autor = Column('autor', Unicode)
    jahr = Column('jahr', Unicode)
    auftraggeber = Column('auftraggeber', Unicode)
    weblink_de = Column('weblink_de', Unicode)
    weblink_fr = Column('weblink_fr', Unicode)
    weblink_en = Column('weblink_en', Unicode)
    weblink_it = Column('weblink_it', Unicode)
    download = Column('download', Unicode)
    legend = Column('legend', Integer)
    the_geom = Column(Geometry2D)

register(GeologieGeothermischePotenzialstudien.__bodId__, GeologieGeothermischePotenzialstudien)


class GeologieGeotechnikGk200(Base, Vector):
    __tablename__ = 'geotechnik_gk200_lgd'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geotechnik_gk200.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-gk200'
    __label__ = 'file_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    file_name = Column('file_name', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeotechnikGk200.__bodId__, GeologieGeotechnikGk200)


class TiefenGeothermieProjekte:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    owner = Column('owner', Unicode)
    status_de = Column('status_de', Unicode)
    status_fr = Column('status_fr', Unicode)
    status_it = Column('status_it', Unicode)
    status_en = Column('status_en', Unicode)
    system_de = Column('system_de', Unicode)
    system_fr = Column('system_fr', Unicode)
    system_it = Column('system_it', Unicode)
    system_en = Column('system_en', Unicode)
    purpose_de = Column('purpose_de', Unicode)
    purpose_fr = Column('purpose_fr', Unicode)
    purpose_it = Column('purpose_it', Unicode)
    purpose_en = Column('purpose_en', Unicode)
    canton = Column('canton', Unicode)
    municipality_de = Column('municipality_de', Unicode)
    municipality_fr = Column('municipality_fr', Unicode)
    municipality_it = Column('municipality_it', Unicode)
    municipality_en = Column('municipality_en', Unicode)
    res_tvd = Column('res_tvd', Integer)
    reservoir = Column('reservoir', Unicode)
    temperature = Column('temperature', Unicode)
    year = Column('year', Unicode)
    subsidy_de = Column('subsidy_de', Unicode)
    subsidy_fr = Column('subsidy_fr', Unicode)
    subsidy_it = Column('subsidy_it', Unicode)
    subsidy_en = Column('subsidy_en', Unicode)
    download = Column('download', Unicode)
    more_de = Column('more_de', Unicode)
    more_fr = Column('more_fr', Unicode)
    more_it = Column('more_it', Unicode)
    more_en = Column('more_en', Unicode)
    the_geom = Column(Geometry2D)


class TiefenGeothermieProjektePoint(Base, TiefenGeothermieProjekte, Vector):
    __tablename__ = 'tiefengeothermie_projekte_pkt'
    __template__ = 'templates/htmlpopup/tiefengeothermie_projekte_pkt.mako'
    __bodId__ = 'ch.swisstopo.geologie-tiefengeothermie_projekte'
    __label__ = 'name'
    __extended_info__ = True

register(TiefenGeothermieProjektePoint.__bodId__, TiefenGeothermieProjektePoint)


class TiefenGeothermieProjektePoly(Base, TiefenGeothermieProjekte, Vector):
    __tablename__ = 'tiefengeothermie_projekte_plg'
    __template__ = 'templates/htmlpopup/tiefengeothermie_projekte_plg.mako'
    __bodId__ = 'ch.swisstopo.geologie-tiefengeothermie_projekte'
    __label__ = 'name'
    __extended_info__ = True
    permis_de = Column('permis_de', Unicode)
    permis_fr = Column('permis_fr', Unicode)
    permis_it = Column('permis_it', Unicode)
    permis_en = Column('permis_en', Unicode)
    date = Column('date', Unicode)

register(TiefenGeothermieProjektePoly.__bodId__, TiefenGeothermieProjektePoly)


class Gk500Gensese(Base, Vector):
    __tablename__ = 'gk500_genese'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/gk500-genese.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-gk500-genese'
    # Translatable labels in fr, it, rm, it
    __label__ = 'genese_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    genese_de = Column('genese_de', Unicode)
    genese_fr = Column('genese_fr', Unicode)
    genese_en = Column('genese_en', Unicode)
    genese_it = Column('genese_it', Unicode)
    genese_rm = Column('genese_rm', Unicode)
    bgdi_tooltip_color = Column('bgdi_tooltip_color', Unicode)
    the_geom = Column(Geometry2D)

register(Gk500Gensese.__bodId__, Gk500Gensese)


class Gk500Gesteinsklassierung(Base, Vector):
    __tablename__ = 'gk500_gesteinsklassierung'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/gk500-gesteinsklassierung.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-gk500-gesteinsklassierung'
    __label__ = 'gestkl_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    # Translatable labels in fr, it, rm, it
    __label__ = 'gestkl_de'
    gestkl_de = Column('gestkl_de', Unicode)
    gestkl_fr = Column('gestkl_fr', Unicode)
    gestkl_en = Column('gestkl_en', Unicode)
    gestkl_it = Column('gestkl_it', Unicode)
    gestkl_rm = Column('gestkl_rm', Unicode)
    bgdi_tooltip_color = Column('bgdi_tooltip_color', Unicode)
    the_geom = Column(Geometry2D)

register(Gk500Gesteinsklassierung.__bodId__, Gk500Gesteinsklassierung)


class Gk500LithologieHauptgruppen(Base, Vector):
    __tablename__ = 'gk500_lithologie_hauptgruppen'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/lithologie_hauptgruppen.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-gk500-lithologie_hauptgruppen'
    # Translatable labels in fr, it, rm, it
    __label__ = 'bgdi_tooltip_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    bgdi_tooltip_de = Column('bgdi_tooltip_de', Unicode)
    bgdi_tooltip_fr = Column('bgdi_tooltip_fr', Unicode)
    bgdi_tooltip_en = Column('bgdi_tooltip_en', Unicode)
    bgdi_tooltip_it = Column('bgdi_tooltip_it', Unicode)
    bgdi_tooltip_rm = Column('bgdi_tooltip_rm', Unicode)
    bgdi_tooltip_color = Column('bgdi_tooltip_color', Unicode)
    the_geom = Column(Geometry2D)

register(Gk500LithologieHauptgruppen.__bodId__, Gk500LithologieHauptgruppen)


class GeologieHydroKarteGrundwasservorkommen(Base, Vector):
    __tablename__ = 'grundwasservorkommen'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/grundwasservorkommen.mako'
    __bodId__ = 'ch.swisstopo.geologie-hydrogeologische_karte-grundwasservorkommen'
    # Translatable labels in fr
    __label__ = 'type_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    type_de = Column('type_de', Unicode)
    type_fr = Column('type_fr', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieHydroKarteGrundwasservorkommen.__bodId__, GeologieHydroKarteGrundwasservorkommen)


class GeologieHydroKarteGrundwasservulneabilitaet(Base, Vector):
    __tablename__ = 'grundwasservorkommen_plg'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/grundwasservulnerabilitaet.mako'
    __bodId__ = 'ch.swisstopo.geologie-hydrogeologische_karte-grundwasservulnerabilitaet'
    # Translatable labels in fr
    __label__ = 'type_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    type_de = Column('type_de', Unicode)
    type_fr = Column('type_fr', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieHydroKarteGrundwasservulneabilitaet.__bodId__, GeologieHydroKarteGrundwasservulneabilitaet)


class GeologieGeophysikGeothermie(Base, Vector):
    __tablename__ = 'geophysik_geothermie_point'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/stopo_geologie_geophysik_geothermie.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-geothermie'
    __label__ = 'borehole_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    borehole_name = Column('borehole_name', Unicode)
    max_depth = Column('max_depth', Integer)
    heat_flow = Column('heat_flow', Integer)
    reliability_de = Column('reliability_de', Unicode)
    reliability_fr = Column('reliability_fr', Unicode)
    reliability_it = Column('reliability_it', Unicode)
    reliability_en = Column('reliability_en', Unicode)
    uncorrected_temperature_gradient = Column('uncorrected_temperature_gradient', Numeric)
    topography_corrected_temperature_gradient = Column('topography_corrected_temperature_gradient', Numeric)
    thermal_conductivity = Column('thermal_conductivity', Numeric)
    boreholes_swissgeol_ch = Column('boreholes_swissgeol_ch', Unicode)
    assets_swissgeol_ch = Column('assets_swissgeol_ch', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeophysikGeothermie.__bodId__, GeologieGeophysikGeothermie)


class GeologieGeothermieGradient(Base, Vector):
    __tablename__ = 'geothermie_gradient'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/stopo_geologie_geothermie_gradient.mako'
    __bodId__ = 'ch.swisstopo.geologie-geothermie_gradient'
    __label__ = 'borehole_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    borehole_name = Column('borehole_name', Unicode)
    depth_t = Column('depth_t', Integer)
    uncorrected_temperature_gradient = Column('uncorrected_temperature_gradient', Numeric)
    topography_corrected_temperature_gradient = Column('topography_corrected_temperature_gradient', Numeric)
    thermal_conductivity = Column('thermal_conductivity', Numeric)
    boreholes_swissgeol_ch = Column('boreholes_swissgeol_ch', Unicode)
    assets_swissgeol_ch = Column('assets_swissgeol_ch', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeothermieGradient.__bodId__, GeologieGeothermieGradient)


class Geologischer_Deklination(Base, Vector):
    __tablename__ = 'geophysik_deklination'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/deklination.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-deklination'
    __label__ = 'magne'
    id = Column('gid', Integer, primary_key=True)
    magne = Column('magne', Numeric)
    the_geom = Column(Geometry2D)

register(Geologischer_Deklination.__bodId__, Geologischer_Deklination)


class GeologischerInklination(Base, Vector):
    __tablename__ = 'geophysik_inklination'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/inklination.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-inklination'
    __label__ = 'contour'
    id = Column('gid', Integer, primary_key=True)
    contour = Column('contour', Numeric)
    the_geom = Column(Geometry2D)

register(GeologischerInklination.__bodId__, GeologischerInklination)


class GeologischerAeromagnetikJura(Base, Vector):
    __tablename__ = 'gravimetrie_aeromagnetik_jura'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/aeromagnetik_jura.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-aeromagnetische_karte_jura'
    __label__ = 'et_fromatt'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    et_fromatt = Column('et_fromatt', Numeric)
    the_geom = Column(Geometry2D)

register(GeologischerAeromagnetikJura.__bodId__, GeologischerAeromagnetikJura)


class GeologischerAeromagnetikCh(Base, Vector):
    __tablename__ = 'gravimetrie_aeromagnetik_ch'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/aeromagnetik_schweiz.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-aeromagnetische_karte_schweiz'
    __label__ = 'fid'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    et_fromatt = Column('et_fromatt', Numeric)
    the_geom = Column(Geometry2D)

register(GeologischerAeromagnetikCh.__bodId__, GeologischerAeromagnetikCh)


class GeologieIsostatischeAnomalien(Base, Vector):
    __tablename__ = 'schwerekarte_isostatische_anomalien'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/isostatische_anomalien.mako'
    __bodId__ = 'ch.swisstopo.geologie-geodaesie-isostatische_anomalien'
    __label__ = 'et_fromatt'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    et_fromatt = Column('et_fromatt', Numeric)
    the_geom = Column(Geometry2D)

register(GeologieIsostatischeAnomalien.__bodId__, GeologieIsostatischeAnomalien)


class GeologieBouguerAnomalien(Base, Vector):
    __tablename__ = 'geodaesie_bouguer_anomalien'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/bouguer_anomalien.mako'
    __bodId__ = 'ch.swisstopo.geologie-geodaesie-bouguer_anomalien'
    __label__ = 'et_fromatt'
    id = Column('gid', Integer, primary_key=True)
    et_fromatt = Column('et_fromatt', Numeric)
    the_geom = Column(Geometry2D)

register(GeologieBouguerAnomalien.__bodId__, GeologieBouguerAnomalien)


class GeologieGeophysikTotalintensitaet(Base, Vector):
    __tablename__ = 'geophysik_totalintensitaet'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/totalintensitaet.mako'
    __bodId__ = 'ch.swisstopo.geologie-geophysik-totalintensitaet'
    __label__ = 'contour'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    contour = Column('contour', Numeric)
    the_geom = Column(Geometry2D)

register(GeologieGeophysikTotalintensitaet.__bodId__, GeologieGeophysikTotalintensitaet)


class GeologieRohstoffe:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    id = Column('bgdi_id', Integer, primary_key=True)
    type = Column('type', Unicode)
    obname = Column('obname', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    stkind_de = Column('stkind_de', Unicode)
    stkind_fr = Column('stkind_fr', Unicode)
    stkind_it = Column('stkind_it', Unicode)
    stkind_en = Column('stkind_en', Unicode)
    ltkinds_de = Column('ltkinds_de', Unicode)
    ltkinds_fr = Column('ltkinds_fr', Unicode)
    ltkinds_it = Column('ltkinds_it', Unicode)
    ltkinds_en = Column('ltkinds_en', Unicode)
    the_geom = Column(Geometry2D)


class GeologieRohstoffeZiegelAbbau(Base, GeologieRohstoffe, Vector):
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-ziegel_abbau'
    __tablename__ = 'rohstoffe_ziegel_abbau'
    __template__ = 'templates/htmlpopup/rohstoffe_ziegel_abbau.mako'
    __label__ = 'obname'
    infos_url_de = Column('infos_url_de', Unicode)
    infos_url_fr = Column('infos_url_fr', Unicode)
    infos_url_it = Column('infos_url_it', Unicode)
    infos_url_en = Column('infos_url_en', Unicode)
    cpkind = Column('cpkind', Unicode)

register(GeologieRohstoffeZiegelAbbau.__bodId__, GeologieRohstoffeZiegelAbbau)


class GeologieRohstoffeZementAbbauVerarbeitung(Base, GeologieRohstoffe, Vector):
    __tablename__ = 'rohstoffe_zementabbauverarbeitung'
    __template__ = 'templates/htmlpopup/rohstoffe_zement_abbau_verarbeitung.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-zement_abbau_verarbeitung'
    __label__ = 'obname'
    cpkind = Column('cpkind', Unicode)
    edkinds = Column('edkinds', Unicode)
    infos_url_de = Column('infos_url_de', Unicode)
    infos_url_fr = Column('infos_url_fr', Unicode)
    infos_url_it = Column('infos_url_it', Unicode)
    infos_url_en = Column('infos_url_en', Unicode)
    info_url_de = Column('info_url_de', Unicode)
    info_url_fr = Column('info_url_fr', Unicode)
    info_url_it = Column('info_url_it', Unicode)
    info_url_en = Column('info_url_en', Unicode)

register(GeologieRohstoffeZementAbbauVerarbeitung.__bodId__, GeologieRohstoffeZementAbbauVerarbeitung)


class GeologieRohstoffeGipsAbbauVerarbeitung(Base, GeologieRohstoffe, Vector):
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-gips_abbau_verarbeitung'
    __tablename__ = 'rohstoffe_gipsabbauverarbeitung'
    __template__ = 'templates/htmlpopup/rohstoffe_gips_abbau_verarbeitung.mako'
    __label__ = 'obname'
    cpkind = Column('cpkind', Unicode)
    infos_url_de = Column('infos_url_de', Unicode)
    infos_url_fr = Column('infos_url_fr', Unicode)
    infos_url_it = Column('infos_url_it', Unicode)
    infos_url_en = Column('infos_url_en', Unicode)
    emkinds_de = Column('emkinds_de', Unicode)
    emkinds_fr = Column('emkinds_fr', Unicode)
    emkinds_it = Column('emkinds_it', Unicode)
    emkinds_en = Column('emkinds_en', Unicode)

register(GeologieRohstoffeGipsAbbauVerarbeitung.__bodId__, GeologieRohstoffeGipsAbbauVerarbeitung)


class GeologieRohstoffeKiesAbbauVerarbeitung(Base, GeologieRohstoffe, Vector):
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-kies_abbau_verarbeitung'
    __tablename__ = 'rohstoffe_kiesabbauverarbeitung'
    __template__ = 'templates/htmlpopup/rohstoffe_kies_abbau_verarbeitung.mako'
    __label__ = 'obname'
    emkinds_de = Column('emkinds_de', Unicode)
    emkinds_fr = Column('emkinds_fr', Unicode)
    emkinds_it = Column('emkinds_it', Unicode)
    emkinds_en = Column('emkinds_en', Unicode)

register(GeologieRohstoffeKiesAbbauVerarbeitung.__bodId__, GeologieRohstoffeKiesAbbauVerarbeitung)


class GeologieRohstoffeIndustrieminerale(Base, Vector):
    __tablename__ = 'rohstoffe_industrieminerale'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_industrieminerale.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-industrieminerale'
    __label__ = 'obname'
    id = Column('obid', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    rskind_de = Column('rskind_de', Unicode)
    rskind_fr = Column('rskind_fr', Unicode)
    rskind_it = Column('rskind_it', Unicode)
    rskind_en = Column('rskind_en', Unicode)
    is_crm_eu_de = Column('is_crm_eu_de', Unicode)
    is_crm_eu_fr = Column('is_crm_eu_fr', Unicode)
    is_crm_eu_it = Column('is_crm_eu_it', Unicode)
    is_crm_eu_en = Column('is_crm_eu_en', Unicode)
    crm_etransition_de = Column('crm_etransition_de', Unicode)
    crm_etransition_fr = Column('crm_etransition_fr', Unicode)
    crm_etransition_it = Column('crm_etransition_it', Unicode)
    crm_etransition_en = Column('crm_etransition_en', Unicode)
    crm_factsheet_link = Column('crm_factsheet_link', Unicode)
    mat_min_link_de = Column('mat_min_link_de', Unicode)
    mat_min_link_fr = Column('mat_min_link_fr', Unicode)
    mat_min_link_it = Column('mat_min_link_it', Unicode)
    mat_min_link_en = Column('mat_min_link_en', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeIndustrieminerale.__bodId__, GeologieRohstoffeIndustrieminerale)


class GeologieRohstoffeKohlenBitumenErdgas(Base, Vector):
    __tablename__ = 'rohstoffe_kohlenbitumenerdgas'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_kohlen_bitumen_erdgas.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-kohlen_bitumen_erdgas'
    __label__ = 'obname'
    id = Column('obid', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    obnamealt = Column('obnamealt', Unicode)
    erkinds = Column('erkinds', Unicode)
    ederkinds = Column('ederkinds', Unicode)
    emkinds = Column('emkinds', Unicode)
    stkind = Column('stkind', Unicode)
    purl = Column('purl', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeKohlenBitumenErdgas.__bodId__, GeologieRohstoffeKohlenBitumenErdgas)


class GeologieRohstoffeVererzungen(Base, Vector):
    __tablename__ = 'rohstoffe_vererzungen'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_vererzungen.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-vererzungen'
    __label__ = 'obname'
    id = Column('obid', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    grkind_de = Column('grkind_de', Unicode)
    grkind_fr = Column('grkind_fr', Unicode)
    grkind_it = Column('grkind_it', Unicode)
    grkind_en = Column('grkind_en', Unicode)
    rselids = Column('rselids', Unicode)
    crm_relevance_de = Column('crm_relevance_de', Unicode)
    crm_relevance_fr = Column('crm_relevance_fr', Unicode)
    crm_relevance_it = Column('crm_relevance_it', Unicode)
    crm_relevance_en = Column('crm_relevance_en', Unicode)
    crm_factsheets_link = Column('crm_factsheets_link', Unicode)
    mat_min_link_de = Column('mat_min_link_de', Unicode)
    mat_min_link_fr = Column('mat_min_link_fr', Unicode)
    mat_min_link_it = Column('mat_min_link_it', Unicode)
    mat_min_link_en = Column('mat_min_link_en', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeVererzungen.__bodId__, GeologieRohstoffeVererzungen)


class GeologieRohstoffeSalzAbbauVerarbeitung(Base, Vector):
    __tablename__ = 'rohstoffe_salzabbauverarbeitung'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_salz_abbau_verarbeitung.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-salz_abbau_verarbeitung'
    __label__ = 'obname'
    id = Column('obid', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    obnamealt = Column('obnamealt', Unicode)
    ockind = Column('ockind', Unicode)
    ltkind = Column('ltkind', Unicode)
    emkinds = Column('emkinds', Unicode)
    pckind = Column('pckind', Unicode)
    cpkind = Column('cpkind', Unicode)
    stkind = Column('stkind', Unicode)
    clkind = Column('clkind', Unicode)
    purl = Column('purl', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeSalzAbbauVerarbeitung.__bodId__, GeologieRohstoffeSalzAbbauVerarbeitung)


class GeologieRohstoffeNaturwerksteineAbbau(Base, Vector):
    __tablename__ = 'rohstoffe_naturwerksteineabbau_pnt'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_naturwerksteine_abbau.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-naturwerksteine_abbau'
    __label__ = 'obname'
    id = Column('bgdi_id', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    type = Column('type', Unicode)
    cpkind = Column('cpkind', Unicode)
    stkind_de = Column('stkind_de', Unicode)
    stkind_fr = Column('stkind_fr', Unicode)
    stkind_it = Column('stkind_it', Unicode)
    stkind_en = Column('stkind_en', Unicode)
    ltkinds_de = Column('ltkinds_de', Unicode)
    ltkinds_fr = Column('ltkinds_fr', Unicode)
    ltkinds_it = Column('ltkinds_it', Unicode)
    ltkinds_en = Column('ltkinds_en', Unicode)
    trade_name = Column('trade_name', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeNaturwerksteineAbbau.__bodId__, GeologieRohstoffeNaturwerksteineAbbau)


class GeologieRohstoffeGebrocheneGesteineAbbau(Base, Vector):
    __tablename__ = 'rohstoffe_gebrochenegesteineabbau_pnt'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/rohstoffe_gebrochene_gesteine_abbau.mako'
    __bodId__ = 'ch.swisstopo.geologie-rohstoffe-gebrochene_gesteine_abbau'
    __label__ = 'obname'
    id = Column('bgdi_id', Integer, primary_key=True)
    obname = Column('obname', Unicode)
    type = Column('type', Unicode)
    stkind_de = Column('stkind_de', Unicode)
    stkind_fr = Column('stkind_fr', Unicode)
    stkind_it = Column('stkind_it', Unicode)
    stkind_en = Column('stkind_en', Unicode)
    ltkinds_de = Column('ltkinds_de', Unicode)
    ltkinds_fr = Column('ltkinds_fr', Unicode)
    ltkinds_it = Column('ltkinds_it', Unicode)
    ltkinds_en = Column('ltkinds_en', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieRohstoffeGebrocheneGesteineAbbau.__bodId__, GeologieRohstoffeGebrocheneGesteineAbbau)


class GeologieTektonischeKarteLine(Base, Vector):
    __tablename__ = 'tektonische_karte_line'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/tektonische_karte_line.mako'
    __bodId__ = 'ch.swisstopo.geologie-tektonische_karte'
    __label__ = 'kind_de'
    id = Column('fid', Integer, primary_key=True)
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)
    kind_it = Column('kind_it', Unicode)
    kind_en = Column('kind_en', Unicode)
    name_de = Column('name_de', Unicode)
    name_fr = Column('name_fr', Unicode)
    name_it = Column('name_it', Unicode)
    name_en = Column('name_en', Unicode)
    status_de = Column('status_de', Unicode)
    status_fr = Column('status_fr', Unicode)
    status_it = Column('status_it', Unicode)
    status_en = Column('status_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieTektonischeKarteLine.__bodId__, GeologieTektonischeKarteLine)


class GeologieTektonischeKartePoly(Base, Vector):
    __tablename__ = 'tektonische_karte_flaechen'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/tektonische_karte_poly.mako'
    __bodId__ = 'ch.swisstopo.geologie-tektonische_karte'
    __label__ = 'litho_de'
    id = Column('fid', Integer, primary_key=True)
    litho_de = Column('litho_de', Unicode)
    litho_fr = Column('litho_fr', Unicode)
    litho_it = Column('litho_it', Unicode)
    litho_en = Column('litho_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieTektonischeKartePoly.__bodId__, GeologieTektonischeKartePoly)


class GeologieTektonischeKarteUnit(Base, Vector):
    __tablename__ = 'tektonische_karte_units'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/tektonische_karte_unit.mako'
    __bodId__ = 'ch.swisstopo.geologie-tektonische_karte'
    __label__ = 'litho_de'
    id = Column('fid', Integer, primary_key=True)
    tecto_1_de = Column('tecto_1_de', Unicode)
    tecto_1_fr = Column('tecto_1_fr', Unicode)
    tecto_1_it = Column('tecto_1_it', Unicode)
    tecto_1_en = Column('tecto_1_en', Unicode)
    tecto_2_de = Column('tecto_2_de', Unicode)
    tecto_2_fr = Column('tecto_2_fr', Unicode)
    tecto_2_it = Column('tecto_2_it', Unicode)
    tecto_2_en = Column('tecto_2_en', Unicode)
    tecto_3_de = Column('tecto_3_de', Unicode)
    tecto_3_fr = Column('tecto_3_fr', Unicode)
    tecto_3_it = Column('tecto_3_it', Unicode)
    tecto_3_en = Column('tecto_3_en', Unicode)
    tecto_4_de = Column('tecto_4_de', Unicode)
    tecto_4_fr = Column('tecto_4_fr', Unicode)
    tecto_4_it = Column('tecto_4_it', Unicode)
    tecto_4_en = Column('tecto_4_en', Unicode)
    litho_de = Column('litho_de', Unicode)
    litho_fr = Column('litho_fr', Unicode)
    litho_it = Column('litho_it', Unicode)
    litho_en = Column('litho_en', Unicode)
    origin_de = Column('origin_de', Unicode)
    origin_fr = Column('origin_fr', Unicode)
    origin_it = Column('origin_it', Unicode)
    origin_en = Column('origin_en', Unicode)
    notice = Column('notice', Unicode)
    legende_de = Column('legende_de', Unicode)
    legende_fr = Column('legende_fr', Unicode)
    legende_it = Column('legende_it', Unicode)
    legende_en = Column('legende_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieTektonischeKarteUnit.__bodId__, GeologieTektonischeKarteUnit)


class GeologieEiszeitLgm(Base, Vector):
    __tablename__ = 'eiszeit_lgm500'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/eiszeit_lgm.mako'
    __bodId__ = 'ch.swisstopo.geologie-eiszeit-lgm'
    __label__ = 'ads_name'
    id = Column('bgdi_id', Integer, primary_key=True)
    ads_name = Column('ads_name', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieEiszeitLgm.__bodId__, GeologieEiszeitLgm)


class GeologieGesteinsdichte(Base, Vector):
    __tablename__ = 'gesteinsdichte'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geol_gesteinsdichte.mako'
    __bodId__ = 'ch.swisstopo.geologie-gesteinsdichte'
    __label__ = 'saphyr_n'
    id = Column('bgdi_id', Integer, primary_key=True)
    saphyr_n = Column('saphyr_n', Unicode)
    rhob_m = Column('rhob_m', Integer)
    rhob_med = Column('rhob_med', Integer)
    rhob_sd = Column('rhob_sd', Integer)
    rhob_anz = Column('rhob_anz', Integer)
    rhob_p05 = Column('rhob_p05', Integer)
    rhob_p25 = Column('rhob_p25', Integer)
    rhob_p75 = Column('rhob_p75', Integer)
    rhob_p95 = Column('rhob_p95', Integer)
    saphyr_pdf = Column('saphyr_pdf', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGesteinsdichte.__bodId__, GeologieGesteinsdichte)


class Swisstlm3dEisenbahn50000(Base, Vector):
    __tablename__ = 'eisenbahn_50000_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-eisenbahn.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-eisenbahnnetz'
    __label__ = 'objektart'
    __minscale__ = 50000
    id = Column('bgdi_id', Integer, primary_key=True)
    objectid = Column('objectid', Integer)
    objektart = Column('objektart', Integer)
    verkehrsmittel = Column('verkehrsmittel', Integer)
    standseilbahn = Column('standseilbahn', Integer)
    zahnradbahn = Column('zahnradbahn', Integer)
    ausser_betrieb = Column('ausser_betrieb', Integer)
    the_geom = Column(Geometry2D)

register(Swisstlm3dEisenbahn50000.__bodId__, Swisstlm3dEisenbahn50000)


class Swisstlm3dEisenbahn(Base, Vector):
    __tablename__ = 'eisenbahn'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-eisenbahn.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-eisenbahnnetz'
    __label__ = 'objektart'
    __maxscale__ = 50000
    id = Column('bgdi_id', Integer, primary_key=True)
    objectid = Column('objectid', Integer)
    objektart = Column('objektart', Integer)
    verkehrsmittel = Column('verkehrsmittel', Integer)
    standseilbahn = Column('standseilbahn', Integer)
    zahnradbahn = Column('zahnradbahn', Integer)
    ausser_betrieb = Column('ausser_betrieb', Integer)
    the_geom = Column(Geometry2D)

register(Swisstlm3dEisenbahn.__bodId__, Swisstlm3dEisenbahn)


class Swisstlm3dUebrigerverkehr25000(Base, Vector):
    __tablename__ = 'uebrige_bahn_25000_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-uebrige_bahn.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-uebrigerverkehr'
    __label__ = 'objektart'
    __minscale__ = 25000
    id = Column('bgdi_id', Integer, primary_key=True)
    objektart = Column('objektart', Integer)
    name = Column('name', Unicode)
    ausser_betrieb = Column('ausser_betrieb', Integer)
    the_geom = Column(Geometry2D)

register(Swisstlm3dUebrigerverkehr25000.__bodId__, Swisstlm3dUebrigerverkehr25000)


class Swisstlm3dUebrigerverkehr(Base, Vector):
    __tablename__ = 'uebrige_bahn'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-uebrige_bahn.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-uebrigerverkehr'
    __label__ = 'objektart'
    __maxscale__ = 25000
    id = Column('bgdi_id', Integer, primary_key=True)
    objektart = Column('objektart', Integer)
    name = Column('name', Unicode)
    ausser_betrieb = Column('ausser_betrieb', Integer)
    the_geom = Column(Geometry2D)

register(Swisstlm3dUebrigerverkehr.__bodId__, Swisstlm3dUebrigerverkehr)


class Swisstlm3dGewaessernetz(Base, Vector):
    __tablename__ = 'gewaessernetz_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-fliessgewaesser.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-gewaessernetz'
    __label__ = 'objektart'
    id = Column('id', Integer, primary_key=True)
    objektart = Column('objektart', Integer)
    name = Column('name', Unicode)
    gwl_nr = Column('gwl_nr', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dGewaessernetz.__bodId__, Swisstlm3dGewaessernetz)


class Swisstlm3dStrassen500000(Base, Vector):
    __tablename__ = 'strasse_500000_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-strassen.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-strassen'
    __label__ = 'objektart'
    __minscale__ = 500000
    id = Column('bgdi_id', Integer, primary_key=True)
    strassenname = Column('strassenname', Unicode)
    objektart = Column('objektart', Integer)
    belagsart = Column('belagsart', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbedeutung = Column('verkehrsbedeutung', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbeschraenkung = Column('verkehrsbeschraenkung', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dStrassen500000.__bodId__, Swisstlm3dStrassen500000)


class Swisstlm3dStrassen100000(Base, Vector):
    __tablename__ = 'strasse_100000_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-strassen.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-strassen'
    __label__ = 'objektart'
    __maxscale__ = 500000
    __minscale__ = 100000
    id = Column('bgdi_id', Integer, primary_key=True)
    strassenname = Column('strassenname', Unicode)
    objektart = Column('objektart', Integer)
    belagsart = Column('belagsart', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbedeutung = Column('verkehrsbedeutung', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbeschraenkung = Column('verkehrsbeschraenkung', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dStrassen100000.__bodId__, Swisstlm3dStrassen100000)


class Swisstlm3dStrassen10000(Base, Vector):
    __tablename__ = 'strasse_10000_tooltip'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-strassen.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-strassen'
    __label__ = 'objektart'
    __maxscale__ = 100000
    __minscale__ = 10000
    id = Column('bgdi_id', Integer, primary_key=True)
    strassenname = Column('strassenname', Unicode)
    objektart = Column('objektart', Integer)
    belagsart = Column('belagsart', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbedeutung = Column('verkehrsbedeutung', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbeschraenkung = Column('verkehrsbeschraenkung', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dStrassen10000.__bodId__, Swisstlm3dStrassen10000)


class Swisstlm3dStrassen(Base, Vector):
    __tablename__ = 'strasse'
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __template__ = 'templates/htmlpopup/swisstlm3d-strassen.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-strassen'
    __label__ = 'objektart'
    __maxscale__ = 10000
    id = Column('bgdi_id', Integer, primary_key=True)
    strassenname = Column('strassenname', Unicode)
    objektart = Column('objektart', Integer)
    belagsart = Column('belagsart', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbedeutung = Column('verkehrsbedeutung', Unicode)
    eigentuemer = Column('eigentuemer', Unicode)
    verkehrsbeschraenkung = Column('verkehrsbeschraenkung', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dStrassen.__bodId__, Swisstlm3dStrassen)


class Swisstlm3dWanderwege(Base, Vector):
    __tablename__ = 'wanderwege_swissmap'
    __table_args__ = ({'schema': 'karto', 'autoload': False})
    __template__ = 'templates/htmlpopup/swissmap_online_wanderwege.mako'
    __bodId__ = 'ch.swisstopo.swisstlm3d-wanderwege'
    __label__ = 'id'
    id = Column('nr', Integer, primary_key=True)
    hikingtype = Column('hikingtype', Unicode)
    bridgetype = Column('bridgetype', Unicode)
    tunneltype = Column('tunneltype', Unicode)
    the_geom = Column(Geometry2D)

register(Swisstlm3dWanderwege.__bodId__, Swisstlm3dWanderwege)


class VerschiebungsvektorenTsp1(Base, Vector):
    __tablename__ = 'verschiebungsvektoren_tsp1'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/verschiebungsvektoren_tps1.mako'
    __bodId__ = 'ch.swisstopo.verschiebungsvektoren-tsp1'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    fid = Column('id', Integer)
    name = Column('name', Unicode)
    type = Column('type', Unicode)
    e_lv03 = Column('e_lv03', Numeric)
    e_lv95 = Column('e_lv95', Numeric)
    n_lv03 = Column('n_lv03', Numeric)
    n_lv95 = Column('n_lv95', Numeric)
    de = Column('de', Numeric)
    dn = Column('dn', Numeric)
    fs = Column('fs', Numeric)
    the_geom = Column(Geometry2D)

register(VerschiebungsvektorenTsp1.__bodId__, VerschiebungsvektorenTsp1)


class VerschiebungsvektorenTsp2(Base, Vector):
    __tablename__ = 'verschiebungsvektoren_tsp2'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/verschiebungsvektoren_tps2.mako'
    __bodId__ = 'ch.swisstopo.verschiebungsvektoren-tsp2'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    fid = Column('id', Integer)
    name = Column('name', Unicode)
    type = Column('type', Unicode)
    e_lv03 = Column('e_lv03', Numeric)
    e_lv95 = Column('e_lv95', Numeric)
    n_lv03 = Column('n_lv03', Numeric)
    n_lv95 = Column('n_lv95', Numeric)
    de = Column('de', Numeric)
    dn = Column('dn', Numeric)
    fs = Column('fs', Numeric)
    the_geom = Column(Geometry2D)

register(VerschiebungsvektorenTsp2.__bodId__, VerschiebungsvektorenTsp2)


class SwissmapOnlineWanderwege(Base, Vector):
    __tablename__ = 'wanderwege_swissmap'
    __table_args__ = ({'schema': 'karto', 'autoload': False, 'extend_existing': True})
    __template__ = 'templates/htmlpopup/swissmap_online_wanderwege.mako'
    __bodId__ = 'ch.swisstopo-karto.wanderwege'
    __label__ = 'id'
    id = Column('nr', Integer, primary_key=True)
    hikingtype = Column('hikingtype', Unicode)
    bridgetype = Column('bridgetype', Unicode)
    tunneltype = Column('tunneltype', Unicode)
    the_geom = Column(Geometry2D)

register(SwissmapOnlineWanderwege.__bodId__, SwissmapOnlineWanderwege)


class PLZOrtschaften(Base, Vector):
    __tablename__ = 'amtovz_ortschaften'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/gabmo_plz.mako'
    __bodId__ = 'ch.swisstopo-vd.ortschaftenverzeichnis_plz'
    __label__ = 'plz'
    id = Column('os_uuid', Unicode, primary_key=True)
    plz = Column('plz', Integer)
    zusziff = Column('zusziff', Unicode)
    langtext = Column('langtext', Unicode)
    status = Column('status', Unicode)
    modified = Column('modified', DateTimeChsdi)
    bgdi_created = Column('bgdi_created', Unicode)
    the_geom = Column(Geometry2D)

register(PLZOrtschaften.__bodId__, PLZOrtschaften)


class GeometaPNF(Base, Vector):
    __tablename__ = 'amopnf_pnf'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/metadata_pnf.mako'
    __bodId__ = 'ch.swisstopo-vd.geometa-periodische_nachfuehrung'
    __label__ = 'description'
    id = Column('bgdi_id', Integer, primary_key=True)
    canton = Column('canton', Unicode)
    description = Column('description', Unicode)
    year = Column('year', Integer)
    the_geom = Column('the_geom', Geometry2D)

register(GeometaPNF.__bodId__, GeometaPNF)


class GeometaStandav(Base, Vector):
    __tablename__ = 'amogr_standav'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/metadata_standav.mako'
    __bodId__ = 'ch.swisstopo-vd.geometa-standav'
    __label__ = 'idn'
    id = Column('bgdi_id', Integer, primary_key=True)
    canton = Column('canton', Unicode)
    idn = Column('id', Unicode)
    quality = Column('quality', Integer)
    quality_de = Column('quality_de', Unicode)
    quality_fr = Column('quality_fr', Unicode)
    quality_it = Column('quality_it', Unicode)
    quality_en = Column('quality_en', Unicode)
    the_geom = Column('the_geom', Geometry2D)

register(GeometaStandav.__bodId__, GeometaStandav)


class GeometaGemeinde(Base, Vector):
    __tablename__ = 'amogr_gemeinde'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/gemeinde.mako'
    __bodId__ = 'ch.swisstopo-vd.geometa-gemeinde'
    __label__ = 'gemeindename'
    __returnedGeometry__ = 'the_geom_gen50'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    gemeindename = Column('gemeindename', Unicode)
    kanton = Column('kanton', Unicode)
    flaeche_ha = Column('flaeche_ha', Unicode)
    bfs_nr = Column('bfs_nr', Integer)
    pdf_liste = Column('pdf_liste', Unicode)
    abgabestelle = Column('abgabestelle', Unicode)
    bgdi_created = Column('bgdi_created', Unicode)
    the_geom_gen50 = Column('the_geom_gen50', Geometry2D)
    the_geom = Column('the_geom', Geometry2D)

register(GeometaGemeinde.__bodId__, GeometaGemeinde)


class GeometaGrundbuch(Base, Vector):
    __tablename__ = 'amogr_grundbuch'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/grundbuch.mako'
    __bodId__ = 'ch.swisstopo-vd.geometa-grundbuch'
    __label__ = 'ortsteil_grundbuch'
    __returnedGeometry__ = 'the_geom_gen50'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    ortsteil_grundbuch = Column('ortsteil_grundbuch', Unicode)
    grundbuchfuehrung_d = Column('grundbuchfuehrung_d', Unicode)
    grundbuchfuehrung_f = Column('grundbuchfuehrung_f', Unicode)
    grundbuchfuehrung_i = Column('grundbuchfuehrung_i', Unicode)
    grundbuchkreis = Column('grundbuchkreis', Unicode)
    adresse = Column('adresse', Unicode)
    telefon = Column('telefon', Unicode)
    email = Column('email', Unicode)
    bgdi_created = Column('bgdi_created', Unicode)
    the_geom_gen50 = Column('the_geom_gen50', Geometry2D)
    the_geom = Column('the_geom', Geometry2D)

register(GeometaGrundbuch.__bodId__, GeometaGrundbuch)


class GeometaNfGeom(Base, Vector):
    __tablename__ = 'amogr_nfgeom'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/nfgeom.mako'
    __bodId__ = 'ch.swisstopo-vd.geometa-nfgeom'
    __label__ = 'name'
    __returnedGeometry__ = 'the_geom_gen50'
    id = Column('gid', Integer, primary_key=True)
    name = Column('name', Unicode)
    firmenname = Column('firmenname', Unicode)
    adresse = Column('adresse', Unicode)
    telefon = Column('telefon', Unicode)
    email = Column('email', Unicode)
    stellvertreter = Column('ist_stellvertreter', Boolean)
    bgdi_created = Column('bgdi_created', Unicode)
    the_geom_gen50 = Column('the_geom_gen50', Geometry2D)
    the_geom = Column('the_geom', Geometry2D)

register(GeometaNfGeom.__bodId__, GeometaNfGeom)


class Oerebkataster:
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/oerebkataster.mako'
    __bodId__ = 'ch.swisstopo-vd.stand-oerebkataster'
    __label__ = 'gemeindename'
    id = Column('gid', Integer, primary_key=True)
    fid = Column('id', Integer)
    gemeindename = Column('gemeindename', Unicode)
    kanton = Column('kanton', Unicode)
    oereb_status_de = Column('oereb_status_de', Unicode)
    oereb_status_fr = Column('oereb_status_fr', Unicode)
    oereb_status_it = Column('oereb_status_it', Unicode)
    oereb_status_rm = Column('oereb_status_rm', Unicode)
    oereb_status_en = Column('oereb_status_en', Unicode)
    bfs_nr = Column('bfs_nr', Integer)
    firmenname = Column('firmenname', Unicode)
    adresszeile = Column('adresszeile', Unicode)
    plz = Column('plz', Integer)
    ort = Column('ort', Unicode)
    telefon = Column('telefon', Unicode)
    email = Column('email', Unicode)
    url_oereb = Column('url_oereb', Unicode)
    the_geom = Column(Geometry2D)


class OerebkatasterZoom1(Base, Oerebkataster, Vector):
    __tablename__ = 'view_stand_oereb_parcel'
    oereb_webservice = Column('oereb_webservice', Unicode)
    bgdi_status = Column('bgdi_status', Integer)
    egris_egrid = Column('egris_egrid', Unicode)
    oereb_extract_pdf = Column('oereb_extract_pdf', Unicode)
    oereb_extract_url = Column('oereb_extract_url', Unicode)
    number = Column('number_', Integer)
    realestate_type = Column('realestate_type', Unicode)
    __minscale__ = 1
    __maxscale__ = 50000

register(OerebkatasterZoom1.__bodId__, OerebkatasterZoom1)


class OerebkatasterZoom2(Base, Oerebkataster, Vector):
    __tablename__ = 'view_oereb_nfgeom'
    __minscale__ = 50000

register(OerebkatasterZoom2.__bodId__, OerebkatasterZoom2)


class TransformationBezugsrahmenHoehePunkte(Base, Vector):
    __tablename__ = 'bezugsrahmen_hoehe_pkt'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/transformation_bezugsrahmen_hoehe.mako'
    __bodId__ = 'ch.swisstopo.transformation-bezugsrahmen_hoehe'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    y = Column('y', Numeric)
    x = Column('x', Numeric)
    or_ln02_cm = Column('or_ln02_cm', Numeric)
    the_geom = Column(Geometry2D)

register(TransformationBezugsrahmenHoehePunkte.__bodId__, TransformationBezugsrahmenHoehePunkte)


class TransformationBezugsrahmenHoeheLine5cm(Base, Vector):
    __tablename__ = 'bezugsrahmen_hoehe_line_5cm'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/transformation_bezugsrahmen_hoehe.mako'
    __bodId__ = 'ch.swisstopo.transformation-bezugsrahmen_hoehe'
    __label__ = 'contour'
    __maxscale__ = 500000
    id = Column('bgdi_id', Integer, primary_key=True)
    contour = Column('contour', Numeric)
    layer = Column('layer', Unicode)
    the_geom = Column(Geometry2D)

register(TransformationBezugsrahmenHoeheLine5cm.__bodId__, TransformationBezugsrahmenHoeheLine5cm)


class TransformationBezugsrahmenHoeheLine10cm(Base, Vector):
    __tablename__ = 'bezugsrahmen_hoehe_line_10cm'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/transformation_bezugsrahmen_hoehe.mako'
    __bodId__ = 'ch.swisstopo.transformation-bezugsrahmen_hoehe'
    __label__ = 'contour'
    __minscale__ = 500000
    id = Column('bgdi_id', Integer, primary_key=True)
    contour = Column('contour', Numeric)
    layer = Column('layer', Unicode)
    the_geom = Column(Geometry2D)

register(TransformationBezugsrahmenHoeheLine10cm.__bodId__, TransformationBezugsrahmenHoeheLine10cm)


class HebungsratenLine(Base, Vector):
    __tablename__ = 'hebungsraten_line'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/hebungsraten.mako'
    __bodId__ = 'ch.swisstopo.hebungsraten'
    __label__ = 'contour'
    id = Column('bgdi_id', Integer, primary_key=True)
    contour = Column('contour', Numeric)
    the_geom = Column(Geometry2D)

register(HebungsratenLine.__bodId__, HebungsratenLine)


class HebungsratenPunkt(Base, Vector):
    __tablename__ = 'hebungsraten_pkt'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/hebungsraten.mako'
    __bodId__ = 'ch.swisstopo.hebungsraten'
    __label__ = 'ord_nr'
    id = Column('bgdi_id', Integer, primary_key=True)
    ord_nr = Column('ord_nr', Unicode)
    ort = Column('ort', Unicode)
    v = Column('v', Numeric)
    mfv = Column('mfv', Numeric)
    klasse = Column('klasse', Unicode)
    the_geom = Column(Geometry2D)

register(HebungsratenPunkt.__bodId__, HebungsratenPunkt)


class SpannungsarmeGebiete(Base, Vector):
    __tablename__ = 'spannungsarme_gebiete'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/spannungsarme_gebiete.mako'
    __bodId__ = 'ch.swisstopo.transformationsgenauigkeit'
    __label__ = 'sg_name'
    id = Column('identifier', Unicode, primary_key=True)
    sg_name = Column('sg_name', Unicode)
    vali_date = Column('vali_date', DateTimeChsdi)
    the_geom = Column(Geometry2D)

register(SpannungsarmeGebiete.__bodId__, SpannungsarmeGebiete)


class SpannungsarmeGebieteVD(SpannungsarmeGebiete):
    __bodId__ = 'ch.swisstopo-vd.spannungsarme-gebiete'

register(SpannungsarmeGebieteVD.__bodId__, SpannungsarmeGebieteVD)


class GeologieGeotopePunkte(Base, Vector):
    __tablename__ = 'geotope_pkt'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geotope.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotope'
    __label__ = 'nom'
    id = Column('objectid', Integer, primary_key=True)
    nom = Column('nom', Unicode)
    fix_id = Column('fix_id', Unicode)
    nummer = Column('nummer', Integer)
    the_geom = Column(Geometry2D)

register(GeologieGeotopePunkte.__bodId__, GeologieGeotopePunkte)


class GeologieGeotopeFlaechen(Base, Vector):
    __tablename__ = 'geotope_plg'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geotope.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotope'
    __label__ = 'nom'
    id = Column('objectid', Integer, primary_key=True)
    nom = Column('nom', Unicode)
    fix_id = Column('fix_id', Unicode)
    nummer = Column('nummer', Integer)
    the_geom = Column(Geometry2D)

register(GeologieGeotopeFlaechen.__bodId__, GeologieGeotopeFlaechen)


class GeologieGeotopeKantoneStand(Base, Vector):
    __tablename__ = 'stand_kantonale_geotope'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geotope_kantone_stand.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotope_kantone_stand'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    sigel = Column('sigel', Unicode)
    access_de = Column('access_de', Unicode)
    access_fr = Column('access_fr', Unicode)
    access_it = Column('access_it', Unicode)
    access_en = Column('access_en', Unicode)
    link = Column('link', Unicode)
    kontakt = Column('kontakt', Unicode)
    publikatio_de = Column('publikatio_de', Unicode)
    publikatio_fr = Column('publikatio_fr', Unicode)
    publikatio_it = Column('publikatio_it', Unicode)
    publikatio_en = Column('publikatio_en', Unicode)
    quelle = Column('quelle', Unicode)
    bemerkung_de = Column('bemerkung_de', Unicode)
    bemerkung_fr = Column('bemerkung_fr', Unicode)
    bemerkung_it = Column('bemerkung_it', Unicode)
    bemerkung_en = Column('bemerkung_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieGeotopeKantoneStand.__bodId__, GeologieGeotopeKantoneStand)


class SteineHistBauwerke(Base, Vector):
    __tablename__ = 'geotechnik_steine_historische_bauwerke'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geol_steine_hist_bauwerke.mako'
    __bodId__ = 'ch.swisstopo.geologie-geotechnik-steine_historische_bauwerke'
    __extended_info__ = True
    __label__ = 'objekt'
    id = Column('bgdi_id', Integer, primary_key=True)
    objekt = Column('objekt', Unicode)
    obtyp = Column('obtyp', Unicode)
    ort = Column('ort', Unicode)
    objektteil = Column('objektteil', Unicode)
    age = Column('age', Unicode)
    gestart = Column('gestart', Unicode)
    referenz = Column('referenz', Unicode)
    hyperlink = Column('hyperlink', Unicode)
    abbauort = Column('abbauort', Unicode)
    bemerkung = Column('bemerkung', Unicode)
    the_geom = Column(Geometry2D)

register(SteineHistBauwerke.__bodId__, SteineHistBauwerke)

# Legacy ch.swisstopo.geologie-geocover


class Geocover:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.geologie-geocover'
    __label__ = 'description_de'
    id = Column('bgdi_id', Integer, primary_key=True)
    description_de = Column('description_de', Unicode)
    description_fr = Column('description_fr', Unicode)
    erl_num = Column('erl_num', Unicode)
    ber_num = Column('ber_num', Unicode)
    the_geom = Column(Geometry2D)


class GeocoverExtended(Geocover):
    spec_description_de = Column('spec_description_de', Unicode)
    spec_description_fr = Column('spec_description_fr', Unicode)


class GeocoverLineAux(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_line_aux'
    __template__ = 'templates/htmlpopup/geocover_aux.mako'


class GeocoverPointHydro(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_point_hydro'
    __template__ = 'templates/htmlpopup/geocover_point_hydro.mako'
    azimut = Column('azimut', Unicode)
    depth = Column('depth', Unicode)


class GeocoverPointGeol(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_point_geol'
    __template__ = 'templates/htmlpopup/geocover_point_hydro.mako'
    azimut = Column('azimut', Unicode)
    depth = Column('depth', Unicode)


class GeocoverPointDrill(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_point_drill'
    __template__ = 'templates/htmlpopup/geocover_point_drill.mako'
    azimut = Column('azimut', Unicode)
    depth_1 = Column('depth_1', Unicode)
    description_1_de = Column('description_1_de', Unicode)
    description_1_fr = Column('description_1_fr', Unicode)
    depth_2 = Column('depth_2', Unicode)
    description_2_de = Column('description_2_de', Unicode)
    description_2_fr = Column('description_2_fr', Unicode)
    spec_val = Column('spec_val', Integer)
    rem_de = Column('rem_de', Unicode)
    rem_fr = Column('rem_fr', Unicode)


class GeocoverPointInfo(Base, Geocover, Vector):
    __tablename__ = 'geocover_point_info'
    __template__ = 'templates/htmlpopup/geocover_point_info.mako'


class GeocoverPointStruct(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_point_struct'
    __template__ = 'templates/htmlpopup/geocover_point_struct.mako'
    azimut = Column('azimut', Unicode)
    dip = Column('dip', Unicode)


class GeocoverPolygonAux1(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_polygon_aux_1'
    __template__ = 'templates/htmlpopup/geocover_aux.mako'


class GeocoverPolygonAux2(Base, GeocoverExtended, Vector):
    __tablename__ = 'geocover_polygon_aux_2'
    __template__ = 'templates/htmlpopup/geocover_aux.mako'


class GeocoverPolygonMain(Base, Geocover, Vector):
    __tablename__ = 'geocover_polygon_main'
    __template__ = 'templates/htmlpopup/geocover_polygon.mako'
    litstrat_link_de = Column('litstrat_link_de', Unicode)
    litstrat_link_fr = Column('litstrat_link_fr', Unicode)
    litho_fr = Column('litho_fr', Unicode)
    litho_de = Column('litho_de', Unicode)
    tecto_de = Column('tecto_de', Unicode)
    tecto_fr = Column('tecto_fr', Unicode)
    chrono_fr = Column('chrono_fr', Unicode)
    chrono_de = Column('chrono_de', Unicode)
    orig_description_de = Column('orig_description_de', Unicode)
    orig_description_fr = Column('orig_description_fr', Unicode)

register(Geocover.__bodId__, GeocoverLineAux)
register(Geocover.__bodId__, GeocoverPointHydro)
register(Geocover.__bodId__, GeocoverPointGeol)
register(Geocover.__bodId__, GeocoverPointDrill)
register(Geocover.__bodId__, GeocoverPointInfo)
register(Geocover.__bodId__, GeocoverPointStruct)
register(Geocover.__bodId__, GeocoverPolygonAux1)
register(Geocover.__bodId__, GeocoverPolygonAux2)
register(Geocover.__bodId__, GeocoverPolygonMain)


class SwissGeocover2d:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.swissgeocover2d'
    __label__ = 'label'
    id = Column('bgdi_id', Integer, primary_key=True)
    erl_link = Column('erl_link', Unicode)
    ber_link = Column('ber_link', Unicode)
    the_geom = Column(Geometry2D)


class SwissGeocover2dExtended(SwissGeocover2d):
    spec_de = Column('spec_de', Unicode)
    spec_fr = Column('spec_fr', Unicode)


class SwissGeocover2dBedrock(Base, Vector, SwissGeocover2d):
    __tablename__ = 'swissgeocover2d_bedrock'
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_bedrock'
    __template__ = 'templates/htmlpopup/swissgeocover2d_bedrock.mako'

    gmu_de = Column('gmu_de', Unicode)
    gmu_fr = Column('gmu_fr', Unicode)
    tecto_de = Column('tecto_de', Unicode)
    tecto_fr = Column('tecto_fr', Unicode)
    litho_combined_de = Column('litho_combined_de', Unicode)
    litho_combined_fr = Column('litho_combined_fr', Unicode)
    chrono_combined_de = Column('chrono_combined_de', Unicode)
    chrono_combined_fr = Column('chrono_combined_fr', Unicode)
    correlation_de = Column('correlation_de', Unicode)
    correlation_fr = Column('correlation_fr', Unicode)
    strati_link = Column('strati_link', Unicode)
    litstrat_formation_bank_de = Column('litstrat_formation_bank_de', Unicode)
    litstrat_formation_bank_fr = Column('litstrat_formation_bank_fr', Unicode)
    label = Column('label', Unicode)


register(SwissGeocover2dBedrock.__bodId__, SwissGeocover2dBedrock)


class SwissGeocover2dUnconsolidated(Base, Vector, SwissGeocover2d):
    __tablename__ = 'swissgeocover2d_unco_deposits'
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_unconsolidated'
    __template__ = 'templates/htmlpopup/swissgeocover2d_unconsolidated.mako'
    __label__ = 'label'
    runc_litho_de = Column('runc_litho_de', Unicode)
    runc_litho_fr = Column('runc_litho_fr', Unicode)
    runc_litstrat_de = Column('runc_litstrat_de', Unicode)
    runc_litstrat_fr = Column('runc_litstrat_fr', Unicode)
    runc_chrono_combined_de = Column('runc_chrono_combined_de', Unicode)
    runc_chrono_combined_fr = Column('runc_chrono_combined_fr', Unicode)
    runc_glac_typ_de = Column('runc_glac_typ_de', Unicode)
    runc_glac_typ_fr = Column('runc_glac_typ_fr', Unicode)
    runc_structur_de = Column('runc_structur_de', Unicode)
    runc_structur_fr = Column('runc_structur_fr', Unicode)
    runc_morpholo_de = Column('runc_morpholo_de', Unicode)
    runc_morpholo_fr = Column('runc_morpholo_fr', Unicode)
    runc_chrono_t_de = Column('runc_chrono_t_de', Unicode)
    runc_chrono_t_fr = Column('runc_chrono_t_fr', Unicode)
    runc_chrono_b_de = Column('runc_chrono_b_de', Unicode)
    runc_chrono_b_fr = Column('runc_chrono_b_fr', Unicode)
    label = Column('label', Unicode)


register(SwissGeocover2dUnconsolidated.__bodId__, SwissGeocover2dUnconsolidated)


class SwissGeocover2dSurfaces(Base, Vector, SwissGeocover2dExtended):
    __tablename__ = 'swissgeocover2d_surfaces'
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_surfaces'
    __template__ = 'templates/htmlpopup/swissgeocover2d_surfaces.mako'
    __label__ = 'kind_de'
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)


register(SwissGeocover2dSurfaces.__bodId__, SwissGeocover2dSurfaces)


class SwissGeocover2dLines(Base, Vector, SwissGeocover2dExtended):
    __tablename__ = 'swissgeocover2d_linear_objects'
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_lines'
    __template__ = 'templates/htmlpopup/swissgeocover2d_lines.mako'
    __label__ = 'kind_de'
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)


register(SwissGeocover2dLines.__bodId__, SwissGeocover2dLines)


class SwissGeocover2dTectoLines(Base, Vector, SwissGeocover2dExtended):
    # Shares the swissgeocover_linear_objects PostGIS table
    __tablename__ = 'swissgeocover2d_linear_objects'
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_tecto_lines'
    __template__ = 'templates/htmlpopup/swissgeocover2d_tecto_lines.mako'
    __label__ = 'kind_de'
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)


register(SwissGeocover2dTectoLines.__bodId__, SwissGeocover2dTectoLines)


class SwissGeocover2dPoints(Base, Vector, SwissGeocover2dExtended):
    __tablename__ = 'swissgeocover2d_point_objects'
    __bodId__ = 'ch.swisstopo.geologie-swissgeocover2d_points'
    __template__ = 'templates/htmlpopup/swissgeocover2d_points.mako'
    __label__ = 'kind_de'
    kind = Column('kind', Integer)
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)
    dip = Column('dip', Integer)
    mpla_polarity_de = Column('mpla_polarity_de', Unicode)
    mpla_polarity_fr = Column('mpla_polarity_fr', Unicode)
    abor_ref_number = Column('abor_ref_number', Float)
    azimuth = Column('azimuth', Float)
    abor_depth_fm_a = Column('abor_depth_fm_a', Float)
    abor_fm_a_de = Column('abor_fm_a_de', Unicode)
    abor_fm_a_fr = Column('abor_fm_a_fr', Unicode)
    abor_depth_fm_b = Column('abor_depth_fm_b', Float)
    abor_fm_b_de = Column('abor_fm_b_de', Unicode)
    abor_fm_b_fr = Column('abor_fm_b_fr', Unicode)
    abor_depth_bedr = Column('abor_depth_bedr', Float)
    abor_depth_tot = Column('abor_depth_tot', Float)
    abor_depth_wt = Column('abor_depth_wt', Float)


register(SwissGeocover2dPoints.__bodId__, SwissGeocover2dPoints)


class SwissGeocover2dFossils(Base, Vector, SwissGeocover2dExtended):
    __tablename__ = 'swissgeocover2d_fossils'
    __bodId__ = SwissGeocover2dPoints.__bodId__
    __template__ = 'templates/htmlpopup/swissgeocover2d_fossils.mako'
    __label__ = 'kind_de'
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)


register(SwissGeocover2dPoints.__bodId__, SwissGeocover2dFossils)


class SwissGeocover2dExploitPoints(Base, Vector, SwissGeocover2dExtended):
    __tablename__ = 'swissgeocover2d_exploit_points'  # TODO: rename to geocover_exploit_points
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = SwissGeocover2dPoints.__bodId__
    __template__ = 'templates/htmlpopup/swissgeocover2d_exploit_points.mako'
    __label__ = 'kind_de'
    kind_de = Column('kind_de', Unicode)
    kind_fr = Column('kind_fr', Unicode)

register(SwissGeocover2dPoints.__bodId__, SwissGeocover2dExploitPoints)


class GeolGeocoverMetadata(Base, Vector):
    __tablename__ = 'geocover_meta'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geocover_metadata.mako'
    __bodId__ = 'ch.swisstopo.geologie-geocover.metadata'
    __label__ = 'map_title'
    id = Column('bgdi_id', Integer, primary_key=True)
    map_nbr = Column('map_nbr', Integer)
    map_title = Column('map_title', Unicode)
    scale = Column('scale', Unicode)
    version_de = Column('version_de', Unicode)
    version_fr = Column('version_fr', Unicode)
    version_it = Column('version_it', Unicode)
    version_en = Column('version_en', Unicode)
    basis = Column('basis', Unicode)
    the_geom = Column(Geometry2D)

register(GeolGeocoverMetadata.__bodId__, GeolGeocoverMetadata)


class GeologischerAtlas:
    __table_args__ = ({'schema': 'geol', 'autoload': False, 'extend_existing': True})
    __bodId__ = 'ch.swisstopo.geologie-geologischer_atlas'
    __label__ = 'description'
    id = Column('bgdi_id', Integer, primary_key=True)
    description = Column('description', Unicode)
    erl_num = Column('erl_num', Unicode)
    leg_num = Column('leg_num', Unicode)
    the_geom = Column(Geometry2D)


class GeologischerAtlasLineAux(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_line_aux'
    __template__ = 'templates/htmlpopup/ga25_line_aux.mako'
    spec_description = Column('spec_description', Unicode)


class GeologischerAtlasPointHydro(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_point_hydro'
    __template__ = 'templates/htmlpopup/ga25_point_hydro.mako'
    spec_description = Column('spec_description', Unicode)
    azimut = Column('azimut', Unicode)
    depth = Column('depth', Unicode)


class GeologischerAtlasPointGeol(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_point_geol'
    __template__ = 'templates/htmlpopup/ga25_point_hydro.mako'
    spec_description = Column('spec_description', Unicode)
    azimut = Column('azimut', Unicode)
    depth = Column('depth', Unicode)


class GeologischerAtlasPointDrill(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_point_drill'
    __template__ = 'templates/htmlpopup/ga25_point_drill.mako'
    spec_description = Column('spec_description', Unicode)
    azimut = Column('azimut', Unicode)
    depth_1 = Column('depth_1', Unicode)
    description_1 = Column('description_1', Unicode)
    depth_2 = Column('depth_2', Unicode)
    description_2 = Column('description_2', Unicode)


class GeologischerAtlasPointInfo(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_point_info'
    __template__ = 'templates/htmlpopup/ga25_point_info.mako'


class GeologischerAtlasPointStruct(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_point_struct'
    __template__ = 'templates/htmlpopup/ga25_point_struct.mako'
    spec_description = Column('spec_description', Unicode)
    azimut = Column('azimut', Unicode)
    dip = Column('dip', Unicode)


class GeologischerAtlasPolygonAux1(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_polygon_aux_1'
    __template__ = 'templates/htmlpopup/ga25_polygon.mako'
    tecto = Column('tecto', Unicode)


class GeologischerAtlasPolygonAux2(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_polygon_aux_2'
    __template__ = 'templates/htmlpopup/ga25_polygon.mako'
    tecto = Column('tecto', Unicode)


class GeologischerAtlasPolygonMain(Base, GeologischerAtlas, Vector):
    __tablename__ = 'geologischer_atlas_polygon_main'
    __template__ = 'templates/htmlpopup/ga25_polygon.mako'
    tecto = Column('tecto', Unicode)


register(GeologischerAtlas.__bodId__, GeologischerAtlasLineAux)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPointHydro)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPointGeol)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPointDrill)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPointInfo)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPointStruct)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPolygonAux1)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPolygonAux2)
register(GeologischerAtlas.__bodId__, GeologischerAtlasPolygonMain)


class GeologischerAtlasProfil(Base, Vector):
    __tablename__ = 'geologischer_atlas_profil'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologischer_atlas_profil.mako'
    __bodId__ = 'ch.swisstopo.geologie-geologischer_atlas_profile'
    __label__ = 'id'
    __extended_info__ = True
    id = Column('ga25_id', Unicode, primary_key=True)
    ga25_name = Column('ga25_name', Unicode)
    ga25_no = Column('ga25_no', Integer)
    ga25_edition = Column('ga25_edition', Integer)
    plate_no = Column('plate_no', Unicode)
    section_no = Column('section_no', Unicode)
    section_type_de = Column('section_type_de', Unicode)
    section_type_fr = Column('section_type_fr', Unicode)
    section_type_it = Column('section_type_it', Unicode)
    section_type_en = Column('section_type_en', Unicode)
    scale = Column('scale', Unicode)
    vert_exag = Column('vert_exag', Float)
    author = Column('author', Unicode)
    link_original = Column('link_original', Unicode)
    link_onlineshop_de = Column('link_onlineshop_de', Unicode)
    link_onlineshop_fr = Column('link_onlineshop_fr', Unicode)
    link_onlineshop_it = Column('link_onlineshop_it', Unicode)
    link_onlineshop_en = Column('link_onlineshop_en', Unicode)
    swissgeol_link_de = Column('swissgeol_link_de', Unicode)
    swissgeol_link_fr = Column('swissgeol_link_fr', Unicode)
    swissgeol_link_it = Column('swissgeol_link_it', Unicode)
    swissgeol_link_en = Column('swissgeol_link_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologischerAtlasProfil.__bodId__, GeologischerAtlasProfil)


class Swissnames3d:
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __label__ = 'name'
    __template__ = 'templates/htmlpopup/swissnames3d.mako'
    __bodId__ = 'ch.swisstopo.swissnames3d'
    id = Column('bgdi_id', Integer, primary_key=True)
    objektart = Column('objektart', Unicode)
    objektklasse = Column('objektklasse', Unicode)
    name = Column('name', Unicode)
    sprachcode = Column('sprachcode', Unicode)
    namen_typ = Column('namen_typ', Unicode)
    status = Column('status', Unicode)
    the_geom = Column(Geometry2D)


class Swissnames3dRaster00(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_00'
    __maxscale__ = 25000000
    __minscale__ = 2100000


class Swissnames3dRaster01(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_01'
    __maxscale__ = 2100000
    __minscale__ = 1700000


class Swissnames3dRaster02(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_02'
    __maxscale__ = 1700000
    __minscale__ = 940000


class Swissnames3dRaster03(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_03'
    __maxscale__ = 940000
    __minscale__ = 370000


class Swissnames3dRaster04(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_04'
    __maxscale__ = 370000
    __minscale__ = 180000


class Swissnames3dRaster05(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_05'
    __maxscale__ = 180000
    __minscale__ = 75000


class Swissnames3dRaster06(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_06'
    __maxscale__ = 75000
    __minscale__ = 35000


class Swissnames3dRaster07(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_07'
    __maxscale__ = 35000
    __minscale__ = 18000


class Swissnames3dRaster08(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_08'
    __maxscale__ = 18000
    __minscale__ = 9000


class Swissnames3dRaster09(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_09'
    __maxscale__ = 9000
    __minscale__ = 7000


class Swissnames3dRaster10(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_10'
    __maxscale__ = 7000
    __minscale__ = 3500


class Swissnames3dRaster11(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_11'
    __maxscale__ = 3500
    __minscale__ = 1800


class Swissnames3dRaster12(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_12'
    __maxscale__ = 1800
    __minscale__ = 900


class Swissnames3dRaster13(Base, Swissnames3d, Vector):
    __tablename__ = 'swissnames3d_raster_13'
    __maxscale__ = 900
    __minscale__ = 1


register(Swissnames3d.__bodId__, Swissnames3dRaster00)
register(Swissnames3d.__bodId__, Swissnames3dRaster01)
register(Swissnames3d.__bodId__, Swissnames3dRaster02)
register(Swissnames3d.__bodId__, Swissnames3dRaster03)
register(Swissnames3d.__bodId__, Swissnames3dRaster04)
register(Swissnames3d.__bodId__, Swissnames3dRaster05)
register(Swissnames3d.__bodId__, Swissnames3dRaster06)
register(Swissnames3d.__bodId__, Swissnames3dRaster07)
register(Swissnames3d.__bodId__, Swissnames3dRaster08)
register(Swissnames3d.__bodId__, Swissnames3dRaster09)
register(Swissnames3d.__bodId__, Swissnames3dRaster10)
register(Swissnames3d.__bodId__, Swissnames3dRaster11)
register(Swissnames3d.__bodId__, Swissnames3dRaster12)
register(Swissnames3d.__bodId__, Swissnames3dRaster13)


# Perimeter only layers


class Lotabweichungen(Base, Vector):
    __tablename__ = 'lotabweichungen_nur_punkte'
    __table_args__ = ({'schema': 'geodaesie', 'autoload': False})
    __template__ = 'templates/htmlpopup/lotabweichungen.mako'
    __bodId__ = 'ch.swisstopo.lotabweichungen'
    __label__ = 'name'
    id = Column('id', Integer, primary_key=True)
    name = Column('name', Unicode)
    land = Column('land', Unicode)
    messjahr = Column('messjahr', Integer)
    instrument = Column('instrument', Unicode)
    xi_ch = Column('xi_ch', Float)
    eta_ch = Column('eta_ch', Float)
    xi_etrf = Column('xi_etrf', Float)
    eta_etrf = Column('eta_etrf', Float)
    symbol = Column('symbol', Unicode)
    the_geom = Column(Geometry2D)

register(Lotabweichungen.__bodId__, Lotabweichungen)


class HiksDufourMetadata(Base, Vector):
    __tablename__ = 'view_gridstand_dufour'
    __template__ = 'templates/htmlpopup/dufour_meta.mako'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __bodId__ = 'ch.swisstopo.hiks-dufour.metadata'
    id = Column('kbnum', Unicode, primary_key=True)
    name = Column('kbbez', Unicode)
    the_geom = Column(Geometry2D)

register(HiksDufourMetadata.__bodId__, HiksDufourMetadata)


class HiksSiegfriedMetadata(Base, Vector):
    __tablename__ = 'view_siegfried_metadata'
    __template__ = 'templates/htmlpopup/siegfried_meta.mako'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __bodId__ = 'ch.swisstopo.hiks-siegfried.metadata'
    __label__ = 'name'
    __timeInstant__ = 'year'
    id = Column('gid', Unicode, primary_key=True)
    name = Column('gdwh_mapsheetname', Unicode)
    number = Column('gdwh_mapsheetnumber', Unicode)
    releasekey = Column('gdwh_releasekey', Integer)
    year = Column('year', Integer)
    the_geom = Column(Geometry2D)

register(HiksSiegfriedMetadata.__bodId__, HiksSiegfriedMetadata)


class SwissimageHistMetadata(Base, Vector):
    __tablename__ = 'view_swissimage_metadata'
    __table_args__ = ({'schema': 'datenstand', 'autoload': False})
    __template__ = 'templates/htmlpopup/swissimagehist.mako'
    __bodId__ = 'ch.swisstopo.swissimage-product.metadata'
    __label__ = 'kbnum'
    __timeInstant__ = 'bgdi_flugjahr'
    id = Column('bgdi_id', Integer, primary_key=True)
    kbnum = Column('tilenumber', Unicode)
    flightyear = Column('gdwh_flightyear', Integer)
    gsd = Column('gsd', Unicode)
    colormode = Column('colormode', Unicode)
    bgdi_flugjahr = Column('bgdi_flugjahr', Integer)
    the_geom = Column('the_geom_tooltip', Geometry2D)

register(SwissimageHistMetadata.__bodId__, SwissimageHistMetadata)


class AmtlichesStrassenverzeichnis(Base, Vector):
    __tablename__ = 'strassenverzeichnis_tooltip'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/strassenverzeichnis.mako'
    __bodId__ = 'ch.swisstopo.amtliches-strassenverzeichnis'
    __label__ = 'stn_label'
    __returnedGeometry__ = 'the_geom_hilight'
    __queryable_attributes__ = ['stn_label', 'zip_label', 'com_name', 'com_fosnr', 'str_type']
    id = Column('id', Integer, primary_key=True)
    str_esid = Column('str_esid', Integer)
    stn_label = Column('stn_label', Unicode)
    zip_label = Column('zip_label', Unicode)
    com_name = Column('com_name', Unicode)
    com_fosnr = Column('com_fosnr', Integer)
    str_official = Column('str_official', Integer)
    str_modified = Column('str_modified', Unicode)
    str_type = Column('str_type', Unicode)
    str_children = Column('str_children', Unicode)
    str_parent = Column('str_parent', Unicode)
    str_status = Column('str_status', Unicode)
    the_geom = Column(Geometry2D)
    the_geom_hilight = Column(Geometry2D)

register(AmtlichesStrassenverzeichnis.__bodId__, AmtlichesStrassenverzeichnis)


class AmtlichesStrassenverzeichnisIssues(Base, Vector):
    __tablename__ = 'streetnames_issues'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/strassenverzeichnis_issues.mako'
    __bodId__ = 'ch.swisstopo.amtliches-strassenverzeichnis_issues'
    __label__ = 'str_esid'
    id = Column('bgdi_id', Integer, primary_key=True)
    str_esid = Column('str_esid', Integer)
    stn_label = Column('stn_label', Unicode)
    zip_label = Column('zip_label', Unicode)
    com_fosnr = Column('com_fosnr', Integer)
    com_canton = Column('com_canton', Unicode)
    issue_status = Column('issue_status', Unicode)
    issue_category = Column('issue_category', Unicode)
    issue_description = Column('issue_description', Unicode)
    issue_solution = Column('issue_solution', Unicode)
    the_geom = Column(Geometry2D)

register(AmtlichesStrassenverzeichnisIssues.__bodId__, AmtlichesStrassenverzeichnisIssues)


class CadastralWebMap(Base, Vector):
    __tablename__ = 'view_os_realestate_cwm'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/cadastralwebmap.mako'
    __bodId__ = 'ch.kantone.cadastralwebmap-farbe'
    __label__ = 'ak'
    id = Column('id', Integer, primary_key=True)
    ak = Column('ak', Unicode)
    number = Column('number', Unicode)
    identnd = Column('identnd', Unicode)
    egris_egrid = Column('egris_egrid', Unicode)
    realestate_type = Column('realestate_type', Integer)
    geoportal_url = Column('geoportal_url', Unicode)
    the_geom = Column(Geometry2D)

register(CadastralWebMap.__bodId__, CadastralWebMap)


class CadastralWebMapOpenData(Base, Vector):
    __tablename__ = 'view_os_realestate_vd_opendata'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/cadastralwebmap_opendata.mako'
    __bodId__ = 'ch.swisstopo-vd.amtliche-vermessung'
    __label__ = 'name'
    __extended_info__ = True
    id = Column('id', Integer, primary_key=True)
    bfsnr = Column('bfsnr', Integer)
    ak = Column('ak', Unicode)
    name = Column('name', Unicode)
    number = Column('number', Unicode)
    identnd = Column('identnd', Unicode)
    egris_egrid = Column('egris_egrid', Unicode)
    realestate_type = Column('realestate_type', Integer)
    geoportal_url = Column('geoportal_url', Unicode)
    the_geom = Column(Geometry2D)

register(CadastralWebMapOpenData.__bodId__, CadastralWebMapOpenData)


class Vec25GewaessernetzReferenz(Base, Vector):
    __tablename__ = 'v25_gewaessernetz_ref'
    __table_args__ = ({'schema': 'public', 'autoload': False})
    __template__ = 'templates/htmlpopup/gewaessernetzref.mako'
    __bodId__ = 'ch.swisstopo.vec25-gewaessernetz_referenz'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    gewissnr = Column('gewissnr', Integer)
    gwlnr = Column('gwlnr', Unicode)
    objectval = Column('objectval', Unicode)
    objectval_de = Column('objectval_de', Unicode)
    objectval_fr = Column('objectval_fr', Unicode)
    objectid = Column('objectid', Integer)
    the_geom = Column(Geometry2D)

register(Vec25GewaessernetzReferenz.__bodId__, Vec25GewaessernetzReferenz)


class AktuelleErdbeben(Base, Vector):
    __tablename__ = 'grid_pk1000'
    __table_args__ = ({'schema': 'public', 'autoload': False})
    __template__ = 'templates/htmlpopup/aktuelle_erdbeben.mako'
    __bodId__ = 'ch.bafu.gefahren-aktuelle_erdbeben'
    id = Column('bgdi_id', Integer, primary_key=True)
    the_geom = Column(Geometry2D)

register(AktuelleErdbeben.__bodId__, AktuelleErdbeben)


class AmtlichesAdressVerzeichnis(Base, Vector):
    __tablename__ = 'addressverzeichnis'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/addressverzeichnis.mako'
    __bodId__ = 'ch.swisstopo.amtliches-gebaeudeadressverzeichnis'
    __label__ = 'adr_egaid'
    __queryable_attributes__ = ['adr_egaid', 'bdg_egid', 'adr_edid', 'str_esid', 'stn_label', 'adr_number']
    id = Column('id', BigInteger, primary_key=True)
    adr_egaid = Column('adr_egaid', BigInteger)
    bdg_egid = Column('bdg_egid', BigInteger)
    adr_edid = Column('adr_edid', Integer)
    str_esid = Column('str_esid', Integer)
    stn_label = Column('stn_label', Unicode)
    adr_number = Column('adr_number', Unicode)
    zip_label = Column('zip_label', Unicode)
    com_fosnr = Column('com_fosnr', SmallInteger)
    com_name = Column('com_name', Unicode)
    adr_status = Column('adr_status', Unicode)
    adr_official = Column('adr_official', Boolean)
    bdg_category = Column('bdg_category', Unicode)
    adr_modified = Column('adr_modified', Unicode)
    the_geom = Column(Geometry2D)

register(AmtlichesAdressVerzeichnis.__bodId__, AmtlichesAdressVerzeichnis)


class AmtlichesAdressVerzeichnisIssues:
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __bodId__ = 'ch.swisstopo.amtliches-gebaeudeadressverzeichnis_issues'
    id = Column('id', BigInteger, primary_key=True)
    issue_category = Column('issue_category', Unicode)
    the_geom = Column(Geometry2D)


class AmtlichesAdressVerzeichnisIssuesAddress(Base, AmtlichesAdressVerzeichnisIssues, Vector):
    __tablename__ = 'addressverzeichnis_adr_issues'
    __template__ = 'templates/htmlpopup/addressverzeichnis_issues_addr.mako'
    __label__ = 'adr_egaid'
    adr_egaid = Column('adr_egaid', BigInteger)
    stn_label = Column('stn_label', Unicode)
    adr_number = Column('adr_number', Unicode)
    zip_label = Column('zip_label', Unicode)
    com_fosnr = Column('com_fosnr', SmallInteger)
    com_canton = Column('com_canton', Unicode)
    adr_status = Column('adr_status', Unicode)
    issue_description = Column('issue_description', Unicode)


register(AmtlichesAdressVerzeichnisIssuesAddress.__bodId__, AmtlichesAdressVerzeichnisIssuesAddress)


class AmtlichesAdressVerzeichnisIssuesBuilding(Base, AmtlichesAdressVerzeichnisIssues, Vector):
    __tablename__ = 'addressverzeichnis_bdg_issues'
    __template__ = 'templates/htmlpopup/addressverzeichnis_issues_bdg.mako'
    __bodId__ = 'ch.swisstopo.amtliches-gebaeudeadressverzeichnis_issues'
    __label__ = 'bdg_egid'
    bdg_egid = Column('bdg_egid', Numeric)
    bdg_category = Column('bdg_category', Unicode)
    bdg_gstat = Column('bdg_gstat', Unicode)

register(AmtlichesAdressVerzeichnisIssuesBuilding.__bodId__, AmtlichesAdressVerzeichnisIssuesBuilding)


class GeologieFelslabore(Base, Vector):
    __tablename__ = 'felslabore'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/geologie_felslabore.mako'
    __bodId__ = 'ch.swisstopo.geologie-felslabore'
    __label__ = 'name'
    __extended_info__ = True
    __queryabl_attributes__ = ['name', 'operator']
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    description_de = Column('description_de', Unicode)
    description_fr = Column('description_fr', Unicode)
    description_en = Column('description_en', Unicode)
    operator = Column('operator', Unicode)
    time_frame = Column('time_frame', Unicode)
    website_de = Column('website_de', Unicode)
    website_fr = Column('website_fr', Unicode)
    website_en = Column('website_en', Unicode)
    contact_de = Column('contact_de', Unicode)
    contact_fr = Column('contact_fr', Unicode)
    contact_en = Column('contact_en', Unicode)
    visitor_de = Column('visitor_de', Unicode)
    visitor_fr = Column('visitor_fr', Unicode)
    visitor_en = Column('visitor_en', Unicode)
    partners_de = Column('partners_de', Unicode)
    partners_fr = Column('partners_fr', Unicode)
    partners_en = Column('partners_en', Unicode)
    publ_opr_de = Column('publ_opr_de', Unicode)
    publ_opr_fr = Column('publ_opr_fr', Unicode)
    publ_opr_en = Column('publ_opr_en', Unicode)
    publ_tech_de = Column('publ_tech_de', Unicode)
    publ_tech_fr = Column('publ_tech_fr', Unicode)
    publ_tech_en = Column('publ_tech_en', Unicode)
    research_data = Column('research_data', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieFelslabore.__bodId__, GeologieFelslabore)


class Gletscherausdehnung(Base, Vector):
    __tablename__ = 'view_gletscherausdehnung_tooltip'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/gletscherausdehnung.mako'
    __bodId__ = 'ch.swisstopo.geologie-gletscherausdehnung'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    sgi_id = Column('sgi_id', Unicode)
    area_km2 = Column('area_km2', Float)
    the_geom = Column(Geometry2D)

register(Gletscherausdehnung.__bodId__, Gletscherausdehnung)


class Gletschermaechtigkeit:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.geologie-gletschermaechtigkeit'
    id = Column('bgdi_id', Integer, primary_key=True)
    the_geom = Column(Geometry2D)


class GletschermaechtigkeitGPRProfiles(Base, Gletschermaechtigkeit, Vector):
    __tablename__ = 'gletschermaechtigkeit_gpr_profiles'
    __template__ = 'templates/htmlpopup/gletschermaechtigkeit_gpr_profiles.mako'
    __label__ = 'gpr_prf_name'
    gpr_prf_name = Column('prf_name', Unicode)
    gpr_max_thik = Column('max_thik', Integer)

register(GletschermaechtigkeitGPRProfiles.__bodId__, GletschermaechtigkeitGPRProfiles)


class GletschermaechtigkeitIceThikness(Base, Gletschermaechtigkeit, Vector):
    __tablename__ = 'gletschermaechtigkeit_ice_thinkness'
    __template__ = 'templates/htmlpopup/gletschermaechtigkeit_ice_thikness.mako'
    __label__ = 'pk_sgi'
    pk_sgi = Column('pk_sgi', Unicode)
    name = Column('name', Unicode)
    mean_thick = Column('mean_thick', Integer)
    max_thick = Column('max_thick', Integer)
    volume = Column('volume', Float)
    year_mode = Column('year_mode', Integer)

register(GletschermaechtigkeitIceThikness.__bodId__, GletschermaechtigkeitIceThikness)


class FixpunkteLfp1(Base, Vector):
    __tablename__ = 'punkt_lage_lfp1'
    __table_args__ = ({'schema': 'fida', 'autoload': False})
    __template__ = 'templates/htmlpopup/fida_lfp1.mako'
    __bodId__ = 'ch.swisstopo.fixpunkte-lfp1'
    __label__ = 'id'
    id = Column('pointid', Unicode, primary_key=True)
    punktname = Column('punktname', Unicode)
    nbident = Column('nbident', Unicode)
    status = Column('status', Unicode)
    nummer = Column('nummer', Unicode)
    n95 = Column('n95', Numeric)
    e95 = Column('e95', Numeric)
    h02 = Column('h02', Numeric)
    proto_url = Column('proto_url', Unicode)
    zugang = Column('zugang', Unicode)
    ordnung = Column('ordnung', Unicode)
    l_gen_lv95 = Column('l_gen_lv95', Numeric)
    h_gen_lv95 = Column('h_gen_lv95', Numeric)
    l_zuv_lv95 = Column('l_zuv_lv95', Unicode)
    h_zuv_lv95 = Column('h_zuv_lv95', Unicode)
    bgdi_created = Column('bgdi_created', Unicode)
    kennzeichnung = Column('kennzeichnung', Unicode)
    begehbar = Column('begehbar', Unicode)
    the_geom = Column(Geometry2D)

register(FixpunkteLfp1.__bodId__, FixpunkteLfp1)


class FixpunkteHfp1(Base, Vector):
    __tablename__ = 'punkt_hoehe_hfp1'
    __table_args__ = ({'schema': 'fida', 'autoload': False})
    __template__ = 'templates/htmlpopup/fida_hfp1.mako'
    __bodId__ = 'ch.swisstopo.fixpunkte-hfp1'
    __label__ = 'id'
    id = Column('pointid', Unicode, primary_key=True)
    punktname = Column('punktname', Unicode)
    e95 = Column('e95', Numeric)
    n95 = Column('n95', Numeric)
    h02 = Column('h02', Numeric)
    proto_url = Column('proto_url', Unicode)
    ordnung = Column('ordnung', Unicode)
    zugang = Column('zugang', Unicode)
    h95_ell = Column('h95_ell', Unicode)
    l_gen_lv95 = Column('l_gen_lv95', Numeric)
    h_gen_lv95 = Column('h_gen_lv95', Numeric)
    l_zuv_lv95 = Column('l_zuv_lv95', Unicode)
    h_zuv_lv95 = Column('h_zuv_lv95', Unicode)
    zust_haupt = Column('zust_haupt', Unicode)
    zustaendig = Column('zustaendig', Unicode)
    bgdi_created = Column('bgdi_created', Unicode)
    kennzeichnung = Column('kennzeichnung', Unicode)
    begehbar = Column('begehbar', Unicode)
    the_geom = Column(Geometry2D)

register(FixpunkteHfp1.__bodId__, FixpunkteHfp1)


class FixpunkteLfp2(Base, Vector):
    __tablename__ = 'fixpunkte_lfp2'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/fixpunkte.mako'
    __bodId__ = 'ch.swisstopo.fixpunkte-lfp2'
    __label__ = 'id'
    id = Column('nbident_nummer', Unicode, primary_key=True)
    status = Column('status', Unicode)
    koordinate = Column('koordinate', Unicode)
    hoehe_geom_m = Column('hoehe_geom_m', Unicode)
    url_punktprotokoll = Column('url_punktprotokoll', Unicode)
    punktzeichen = Column('punktzeichen', Unicode)
    kanton = Column('kanton', Unicode)
    zust_name = Column('zust_name', Unicode)
    the_geom = Column(Geometry2D)

register(FixpunkteLfp2.__bodId__, FixpunkteLfp2)


class FixpunkteHfp2(Base, Vector):
    __tablename__ = 'fixpunkte_hfp2'
    __table_args__ = ({'schema': 'vd', 'autoload': False})
    __template__ = 'templates/htmlpopup/fixpunkte.mako'
    __bodId__ = 'ch.swisstopo.fixpunkte-hfp2'
    __label__ = 'id'
    id = Column('nbident_nummer', Unicode, primary_key=True)
    status = Column('status', Unicode)
    koordinate = Column('koordinate', Unicode)
    hoehe_geom_m = Column('hoehe_geom_m', Unicode)
    url_punktprotokoll = Column('url_punktprotokoll', Unicode)
    punktzeichen = Column('punktzeichen', Unicode)
    kanton = Column('kanton', Unicode)
    zust_name = Column('zust_name', Unicode)
    the_geom = Column(Geometry2D)

register(FixpunkteHfp2.__bodId__, FixpunkteHfp2)


class SwisstneBase:
    __table_args__ = ({'schema': 'tlm', 'autoload': False})
    __bodId__ = 'ch.swisstopo.swisstne-base'
    __label__ = 'id'
    id = Column('uuid', Unicode, primary_key=True)
    the_geom = Column(Geometry2D)


class SwisstneBasePoint(Base, SwisstneBase, Vector):
    __tablename__ = 'swisstne_base_point'
    __template__ = 'templates/htmlpopup/swisstne_base_point.mako'

register(SwisstneBase.__bodId__, SwisstneBasePoint)


class SwisstneBaseLine(Base, SwisstneBase, Vector):
    __tablename__ = 'swisstne_base_line'
    __template__ = 'templates/htmlpopup/swisstne_base_line.mako'
    from_node_uuid = Column('from_node_uuid', Unicode)
    to_node_uuid = Column('to_node_uuid', Unicode)
    basetype_de = Column('basetype_de', Unicode)
    basetype_fr = Column('basetype_fr', Unicode)
    basetype_it = Column('basetype_it', Unicode)
    basetype_en = Column('basetype_en', Unicode)

register(SwisstneBase.__bodId__, SwisstneBaseLine)


class SwisstneBasePoly(Base, SwisstneBase, Vector):
    __tablename__ = 'swisstne_base_poly'
    __template__ = 'templates/htmlpopup/swisstne_base_poly.mako'
    type_poly = Column('type', Unicode)
    type_de = Column('type_de', Unicode)
    type_fr = Column('type_fr', Unicode)
    type_it = Column('type_it', Unicode)
    type_en = Column('type_en', Unicode)

register(SwisstneBase.__bodId__, SwisstneBasePoly)


class Reflexionsseismik:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.geologie-reflexionsseismik'
    __extended_info__ = True
    id = Column('bgdi_id', Unicode, primary_key=True)
    alias = Column('alias', Unicode)
    survey = Column('survey', Unicode)
    access_de = Column('access_de', Unicode)
    access_fr = Column('access_fr', Unicode)
    access_it = Column('access_it', Unicode)
    access_en = Column('access_en', Unicode)
    reference = Column('reference', Unicode)
    srd = Column('srd', Unicode)
    domain_de = Column('domain_de', Unicode)
    domain_fr = Column('domain_fr', Unicode)
    domain_it = Column('domain_it', Unicode)
    domain_en = Column('domain_en', Unicode)
    vintage = Column('vintage', Unicode)
    owner = Column('owner', Unicode)
    region = Column('region', Unicode)
    link = Column('link', Unicode)
    download = Column('download', Unicode)
    swissgeol = Column('swissgeol', Unicode)
    the_geom = Column(Geometry2D)


class ReflexionsseismikLine(Base, Reflexionsseismik, Vector):
    __tablename__ = 'geologie_reflexionsseismik_line'
    __template__ = 'templates/htmlpopup/geologie_reflexionsseismik_line.mako'
    __label__ = 'linename'
    linename = Column('linename', Unicode)
    dim_km = Column('dim_km', Float)

register(Reflexionsseismik.__bodId__, ReflexionsseismikLine)


class ReflexionsseismikPoly(Base, Reflexionsseismik, Vector):
    __tablename__ = 'geologie_reflexionsseismik_poly'
    __template__ = 'templates/htmlpopup/geologie_reflexionsseismik_poly.mako'
    __label__ = 'cubename'
    cubename = Column('cubename', Unicode)
    dim_km2 = Column('dim_km2', Float)

register(Reflexionsseismik.__bodId__, ReflexionsseismikPoly)


class Hartsteinabbau:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.geologie-hartsteinabbau'
    id = Column('bgdi_hartstein_id', Integer, primary_key=True)
    the_geom = Column(Geometry2D)


class HartsteinabbauMining(Base, Hartsteinabbau, Vector):
    __tablename__ = 'hartstein_mining'
    __template__ = 'templates/htmlpopup/hartsteinabbau_mining.mako'
    __label__ = 'obname'
    obname = Column('obname', Unicode)
    cpkind = Column('cpkind', Unicode)
    stkind_de = Column('stkind_de', Unicode)
    stkind_fr = Column('stkind_fr', Unicode)
    stkind_it = Column('stkind_it', Unicode)
    stkind_en = Column('stkind_en', Unicode)
    ltkinds_de = Column('ltkinds_de', Unicode)
    ltkinds_fr = Column('ltkinds_fr', Unicode)
    ltkinds_it = Column('ltkinds_it', Unicode)
    ltkinds_en = Column('ltkinds_en', Unicode)
    emkinds_de = Column('emkinds_de', Unicode)
    emkinds_fr = Column('emkinds_fr', Unicode)
    emkinds_it = Column('emkinds_it', Unicode)
    emkinds_en = Column('emkinds_en', Unicode)
    infos_url_de = Column('infos_url_de', Unicode)
    infos_url_fr = Column('infos_url_fr', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)

register(Hartsteinabbau.__bodId__, HartsteinabbauMining)


class HartsteinabbauProduction(Base, Hartsteinabbau, Vector):
    __tablename__ = 'hartstein_production'
    __template__ = 'templates/htmlpopup/hartsteinabbau_production.mako'
    __label__ = 'obname'
    obname = Column('obname', Unicode)
    cpkind = Column('cpkind', Unicode)
    stkind_de = Column('stkind_de', Unicode)
    stkind_fr = Column('stkind_fr', Unicode)
    stkind_it = Column('stkind_it', Unicode)
    stkind_en = Column('stkind_en', Unicode)
    infos_url_de = Column('infos_url_de', Unicode)
    infos_url_fr = Column('infos_url_fr', Unicode)
    purl = Column('purl', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)


register(Hartsteinabbau.__bodId__, HartsteinabbauProduction)


class HartsteinVorkommen(Base, Vector):
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __tablename__ = 'hartstein_vorkommen'
    __bodId__ = 'ch.swisstopo.geologie-hartsteinvorkommen'
    __template__ = 'templates/htmlpopup/hartsteinvorkommen.mako'
    __extended_info__ = True
    id = Column('bgdi_id', Integer, primary_key=True)
    please_note_de = Column('please_note_de', Unicode)
    please_note_fr = Column('please_note_fr', Unicode)
    please_note_it = Column('please_note_it', Unicode)
    please_note_en = Column('please_note_en', Unicode)
    unit_de = Column('unit_de', Unicode)
    unit_fr = Column('unit_fr', Unicode)
    unit_it = Column('unit_it', Unicode)
    unit_en = Column('unit_en', Unicode)
    thickness_concat = Column('thickness_concat', Unicode)
    usable_thickness_concat_de = Column('usable_thickness_concat_de', Unicode)
    usable_thickness_concat_fr = Column('usable_thickness_concat_fr', Unicode)
    usable_thickness_concat_it = Column('usable_thickness_concat_it', Unicode)
    usable_thickness_concat_en = Column('usable_thickness_concat_en', Unicode)
    usability_ratio_concat = Column('usability_ratio_concat', Unicode)
    legend_simple_tooltip_de = Column('legend_simple_tooltip_de', Unicode)
    legend_simple_tooltip_fr = Column('legend_simple_tooltip_fr', Unicode)
    legend_simple_tooltip_it = Column('legend_simple_tooltip_it', Unicode)
    legend_simple_tooltip_en = Column('legend_simple_tooltip_en', Unicode)
    usable_lithologies_de = Column('usable_lithologies_de', Unicode)
    usable_lithologies_fr = Column('usable_lithologies_fr', Unicode)
    usable_lithologies_it = Column('usable_lithologies_it', Unicode)
    usable_lithologies_en = Column('usable_lithologies_en', Unicode)
    not_usable_lithologies_de = Column('not_usable_lithologies_de', Unicode)
    not_usable_lithologies_fr = Column('not_usable_lithologies_fr', Unicode)
    not_usable_lithologies_it = Column('not_usable_lithologies_it', Unicode)
    not_usable_lithologies_en = Column('not_usable_lithologies_en', Unicode)
    elevation = Column('elevation', Integer)
    legend_de = Column('legend_de', Unicode)
    legend_fr = Column('legend_fr', Unicode)
    legend_it = Column('legend_it', Unicode)
    legend_en = Column('legend_en', Unicode)
    data_density_thickness = Column('data_density_thickness', Integer)
    data_density_usability = Column('data_density_usability', Integer)
    level_of_confidence_de = Column('level_of_confidence_de', Unicode)
    level_of_confidence_fr = Column('level_of_confidence_fr', Unicode)
    level_of_confidence_it = Column('level_of_confidence_it', Unicode)
    level_of_confidence_en = Column('level_of_confidence_en', Unicode)
    thickness_boxplot_descr_de = Column('thickness_boxplot_descr_de', Unicode)
    thickness_boxplot_descr_fr = Column('thickness_boxplot_descr_fr', Unicode)
    thickness_boxplot_descr_it = Column('thickness_boxplot_descr_it', Unicode)
    thickness_boxplot_descr_en = Column('thickness_boxplot_descr_en', Unicode)
    thickness_boxplot_filename = Column('thickness_boxplot_filename', Unicode)
    hst_catalog_link = Column('hst_catalog_link', Unicode)
    tech_doc_link = Column('tech_doc_link', Unicode)
    auto_thickness_paper_link = Column('auto_thickness_paper_link', Unicode)
    mat_min_link_de = Column('mat_min_link_en_de', Unicode)
    mat_min_link_fr = Column('mat_min_link_fr_it', Unicode)
    swissgeol_link = Column('swissgeol_link', Unicode)
    the_geom = Column(Geometry2D)

register(HartsteinVorkommen.__bodId__, HartsteinVorkommen)


class GeologieThermaleWaesser(Base, Vector):
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __tablename__ = 'thermal_waters'
    __bodId__ = 'ch.swisstopo.geologie-thermale_waesser'
    __template__ = 'templates/htmlpopup/stopo_geologie_thermale_waesser.mako'
    __extended_info__ = True
    __label__ = 'category_en'
    id = Column('primary_key', Integer, primary_key=True)
    name = Column('name', Unicode)
    sample_temp = Column('sample_temp', Unicode)
    form_temp = Column('form_temp', Unicode)
    discharge = Column('discharge', Unicode)
    ph = Column('ph', Unicode)
    ec = Column('ec', Unicode)
    mineralisation_de = Column('mineralisation_de', Unicode)
    mineralisation_fr = Column('mineralisation_fr', Unicode)
    mineralisation_it = Column('mineralisation_it', Unicode)
    mineralisation_en = Column('mineralisation_en', Unicode)
    chem_type = Column('chem_type', Unicode)
    use_de = Column('use_de', Unicode)
    use_fr = Column('use_fr', Unicode)
    use_it = Column('use_it', Unicode)
    use_en = Column('use_en', Unicode)
    date_measure = Column('date_measure', Unicode)
    annot_de = Column('annot_de', Unicode)
    annot_fr = Column('annot_fr', Unicode)
    annot_it = Column('annot_it', Unicode)
    annot_en = Column('annot_en', Unicode)
    x_lv95 = Column('x_lv95', Integer)
    y_lv95 = Column('y_lv95', Integer)
    elevation = Column('elevation', Integer)
    source1 = Column('source1', Unicode)
    src_link = Column('src_link', Unicode)
    download = Column('download', Unicode)
    swissgeol = Column('swissgeol', Unicode)
    assets_swissgeol = Column('assets_swissgeol', Unicode)
    boreholes_swissgeol = Column('boreholes_swissgeol', Unicode)
    catchwork_type_de = Column('catchwork_type_de', Unicode)
    catchwork_type_fr = Column('catchwork_type_fr', Unicode)
    catchwork_type_it = Column('catchwork_type_it', Unicode)
    catchwork_type_en = Column('catchwork_type_en', Unicode)
    rock_overlay = Column('rock_overlay', Unicode)
    distance = Column('distance', Unicode)
    ref_portal = Column('ref_portal', Unicode)
    sample_interval = Column('sample_interval', Unicode)
    form_temp_depth = Column('form_temp_depth', Unicode)
    hydrogeologic_unit_de = Column('hydrogeologic_unit_de', Unicode)
    hydrogeologic_unit_fr = Column('hydrogeologic_unit_fr', Unicode)
    hydrogeologic_unit_it = Column('hydrogeologic_unit_it', Unicode)
    hydrogeologic_unit_en = Column('hydrogeologic_unit_en', Unicode)
    category_de = Column('category_de', Unicode)
    category_fr = Column('category_fr', Unicode)
    category_it = Column('category_it', Unicode)
    category_en = Column('category_en', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieThermaleWaesser.__bodId__, GeologieThermaleWaesser)


class UnterkuenfteWinter(Base, Vector):
    __table_args__ = ({'schema': 'karto', 'autoload': False})
    __tablename__ = 'unterkuenfte_winter'
    __bodId__ = 'ch.swisstopo.unterkuenfte-winter'
    __template__ = 'templates/htmlpopup/stopo_unterkuenfte_winter.mako'
    __label__ = 'name'
    id = Column('bgdi_id', Integer, primary_key=True)
    name = Column('name', Unicode)
    url_sac_de = Column('url_sac_de', Unicode)
    url_sac_fr = Column('url_sac_fr', Unicode)
    url_sac_it = Column('url_sac_it', Unicode)
    url_sac_en = Column('url_sac_en', Unicode)
    the_geom = Column(Geometry2D)

register(UnterkuenfteWinter.__bodId__, UnterkuenfteWinter)


class HoheitsgrenzpunkteLandesvermessung(Base, Vector):
    __table_args__ = ({'schema': 'hoheitsgrenze', 'autoload': False})
    __tablename__ = 'hoheitsgrenzpunkte_landesvermessung'
    __bodId__ = 'ch.swisstopo.hoheitsgrenzpunkte-landesvermessung'
    __template__ = 'templates/htmlpopup/stopo_hoheitsgrenzpunkte_landesvermessung.mako'
    __label__ = 'nummer'
    id = Column('bgdi_id', Integer, primary_key=True)
    isthoheitsgrenzsteinalt = Column('isthoheitsgrenzsteinalt', Unicode)
    nummer = Column('nummer', Unicode)
    istexaktdefiniert = Column('istexaktdefiniert', Unicode)
    istlagezuverlaessig = Column('istlagezuverlaessig', Unicode)
    punktzeichen = Column('punktzeichen', Unicode)
    lagegenauigkeit = Column('lagegenauigkeit', Unicode)
    the_geom = Column(Geometry2D)

register(HoheitsgrenzpunkteLandesvermessung.__bodId__, HoheitsgrenzpunkteLandesvermessung)


class HoheitsgrenzeLandesvermessung(Base, Vector):
    __table_args__ = ({'schema': 'hoheitsgrenze', 'autoload': False})
    __tablename__ = 'hoheitsgrenze_landesvermessung'
    __bodId__ = 'ch.swisstopo.hoheitsgrenze-landesvermessung'
    __template__ = 'templates/htmlpopup/stopo_hoheitsgrenze_landesvermessung.mako'
    id = Column('bgdi_id', Integer, primary_key=True)
    gueltigkeit = Column('gueltigkeit', Unicode)
    the_geom = Column(Geometry2D)

register(HoheitsgrenzeLandesvermessung.__bodId__, HoheitsgrenzeLandesvermessung)


class GeologieGeomolHoeheTopOmmData:
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __bodId__ = 'ch.swisstopo.geologie-geomol_hoehe_top_omm_data'
    id = Column('bgdi_id', Integer, primary_key=True)
    the_geom = Column(Geometry2D)


class GeologieGeomolHoeheTopOmmDataWells(Base, GeologieGeomolHoeheTopOmmData, Vector):
    __tablename__ = 'view_geomol_hoehe_top_omm_data_wells'
    __template__ = 'templates/htmlpopup/geomol_hoehe_top_omm_data_wells.mako'
    __label__ = 'well_name'
    well_name = Column('well_name', Unicode)
    link_viewer = Column('link_viewer', Unicode)
    link_assets = Column('link_assets', Unicode)
    link_boreholes = Column('link_boreholes', Unicode)

register(GeologieGeomolHoeheTopOmmData.__bodId__, GeologieGeomolHoeheTopOmmDataWells)


class GeologieGeomolHoeheTopOmmDataSeismicAll(Base, GeologieGeomolHoeheTopOmmData, Vector):
    __tablename__ = 'view_geomol_hoehe_top_omm_data_seismic_all'
    __template__ = 'templates/htmlpopup/geomol_hoehe_top_omm_data_seismic_all.mako'
    __label__ = 'line_name'
    line_name = Column('line_name', Unicode)
    link_viewer = Column('link_viewer', Unicode)

register(GeologieGeomolHoeheTopOmmData.__bodId__, GeologieGeomolHoeheTopOmmDataSeismicAll)


class GeologieGeomolHoeheTopOmmDataProfileAll(Base, GeologieGeomolHoeheTopOmmData, Vector):
    __tablename__ = 'view_geomol_hoehe_top_omm_data_profile_all'
    __template__ = 'templates/htmlpopup/geomol_hoehe_top_omm_data_profile_all.mako'
    __label__ = 'profil_name'
    profil_name = Column('profil_name', Unicode)
    link_viewer = Column('link_viewer', Unicode)

register(GeologieGeomolHoeheTopOmmData.__bodId__, GeologieGeomolHoeheTopOmmDataProfileAll)


class FixpunkteAgnes(Base, Vector):
    __tablename__ = 'fixpunkte_agnes'
    __table_args__ = ({'schema': 'fpds', 'autoload': False})
    __template__ = 'templates/htmlpopup/stopo_fixpunkte_agnes.mako'
    __bodId__ = 'ch.swisstopo.fixpunkte-agnes'
    __label__ = 'id'
    id = Column('no', Unicode, primary_key=True)
    url = Column('url', Unicode)
    bgdi_id = Column('bgdi_id', Integer)
    the_geom = Column(Geometry2D)

register(FixpunkteAgnes.__bodId__, FixpunkteAgnes)


class GeologieSwissjura3dProfile(Base, Vector):
    __tablename__ = 'swissjura3d_profile'
    __table_args__ = ({'schema': 'geol', 'autoload': False})
    __template__ = 'templates/htmlpopup/stopo_geologie_swissjura3d_profile.mako'
    __bodId__ = 'ch.swisstopo.geologie-swissjura3d_profile'
    __label__ = 'profilnumm'
    id = Column('bgdi_id', Unicode, primary_key=True)
    profilnumm = Column('profilnumm', Unicode)
    link_profi = Column('link_profi', Unicode)
    document_de = Column('document_de', Unicode)
    document_fr = Column('document_fr', Unicode)
    document_it = Column('document_it', Unicode)
    document_en = Column('document_en', Unicode)
    viewer = Column('viewer', Unicode)
    the_geom = Column(Geometry2D)

register(GeologieSwissjura3dProfile.__bodId__, GeologieSwissjura3dProfile)
