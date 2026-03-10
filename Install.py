from gdo.base.Bulker import Bulker
from gdo.base.Application import Application
from gdo.base.Logger import Logger
from gdo.base.Util import CSV
from gdo.net.GDT_IP import GDT_IP
from gdo.cities.GDO_City import GDO_City
from gdo.cities.GDO_IP2City import GDO_IP2City
from gdo.cities.GDO_State import GDO_State
from gdo.cities.module_cities import module_cities


class Install:

    @staticmethod
    def now():
        Install.install_ipv4()
        Install.install_ipv6()

    @staticmethod
    def install_ipv4() -> None:
        Install.install_ipvx('4', True)

    @staticmethod
    def install_ipv6() -> None:
        Install.install_ipvx('6', False)

    @staticmethod
    def install_ipvx(n: str, cities: bool) -> None:
        # ip_range_start, ip_range_end, country_code, state1, state2, city, postcode, latitude, longitude, timezone
        mod = module_cities.instance()
        path = mod.file_path(f'ip-location-db/dbip-city/dbip-city-ipv{n}.csv.gz')
        fp = None
        row = None
        chunk_size = 500

        columns_ip = GDO_IP2City.table().columns_only('ipc_lo', 'ipc_hi', 'ipc_city')

        bulk_ip = Bulker(GDO_IP2City.table(), columns_ip, True, chunk_size)

        try:
            Application.db().foreign_keys(False)

            states = GDO_State.table()
            cities = GDO_City.table()
            
            processed = 0

            fp = CSV.gzopen(path)
            while (row := CSV.parseGZLine(fp)):
                try:
                    ipmin, ipmax, country_iso, state1, state2, cityname, zip_code, lat, lng, tz = row

                    data_state = {
                        'state_name': state1,
                        'state_name2': state2,
                        'state_country': country_iso,
                    }
                    state = states.get_by_vals(data_state) or GDO_State.blank(data_state).insert()

                    data_city = {
                        'city_name': cityname,
                        'city_zip': zip_code,
                        'city_state': state.get_id(),
                    }
                    if not (city := cities.get_by_vals(data_city)):
                        data_city['city_pos_lat'] = lat
                        data_city['city_pos_lng'] = lng
                        city = GDO_City.blank(data_city).insert()

                    data_ip2c = {
                        'ipc_lo': GDT_IP.ip_to_packed(ipmin),
                        'ipc_hi': GDT_IP.ip_to_packed(ipmax),
                        'ipc_city': city.get_id(),
                    }

                    bulk_ip.add(list(data_ip2c.values()))

                    processed += 1
                    if processed % 1000 == 0:
                        print(processed)

                except Exception as e:
                    Logger.exception(e)
        except Exception:
            raise

        finally:
            bulk_ip.flush()
            Application.db().foreign_keys(True)
            if fp:
                fp.close()

