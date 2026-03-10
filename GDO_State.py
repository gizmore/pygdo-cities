from gdo.base.GDO import GDO
from gdo.base.GDT import GDT
from gdo.core.GDT_AutoInc import GDT_AutoInc
from gdo.core.GDT_String import GDT_String
from gdo.country.GDT_Country import GDT_Country


class GDO_State(GDO):

    def gdo_columns(self) -> list[GDT]:
        return [
            GDT_AutoInc('state_id'),
            GDT_String('state_name'),
            GDT_String('state_name2'),
            GDT_Country('state_country'),
        ]
