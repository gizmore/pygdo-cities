from gdo.base.GDO import GDO
from gdo.base.GDT import GDT
from gdo.cities.GDO_State import GDO_State
from gdo.core.GDT_AutoInc import GDT_AutoInc
from gdo.core.GDT_Object import GDT_Object
from gdo.core.GDT_String import GDT_String
from gdo.maps.GDT_Lat import GDT_Lat
from gdo.maps.GDT_Lng import GDT_Lng


class GDO_City(GDO):

    def gdo_columns(self) -> list[GDT]:
        return [
            GDT_AutoInc('city_id'),
            GDT_String('city_name').maxlen(96).not_null(),
            GDT_String('city_zip').maxlen(16),
            GDT_Object('city_state').table(GDO_State.table()),
            GDT_Lat('city_pos_lat'),
            GDT_Lng('city_pos_lng'),
        ]
