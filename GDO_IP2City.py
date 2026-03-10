from gdo.base.GDO import GDO
from gdo.base.GDT import GDT
from gdo.cities.GDO_City import GDO_City
from gdo.core.GDT_Object import GDT_Object
from gdo.net.GDT_IP import GDT_IP


class GDO_IP2City(GDO):

    def gdo_cached(self) -> bool:
        return False

    def gdo_columns(self) -> list[GDT]:
        return [
            GDT_IP('ipc_lo').binary().primary(),
            GDT_IP('ipc_hi').binary().primary(),
            GDT_Object('ipc_city').table(GDO_City.table()),
        ]
