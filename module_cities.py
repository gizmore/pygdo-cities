from gdo.base.GDO_Module import GDO_Module
from gdo.base.GDO import GDO
from gdo.base.GDT import GDT
from gdo.cities.GDO_City import GDO_City
from gdo.cities.GDO_State import GDO_State
from gdo.cities.GDO_IP2City import GDO_IP2City
from gdo.maps.GDT_Lat import GDT_Lat
from gdo.maps.GDT_Lng import GDT_Lng
from gdo.ui.GDT_Link import GDT_Link

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from gdo.ui.GDT_Page import GDT_Page


class module_cities(GDO_Module):

    def gdo_classes(self) -> list[type[GDO]]:
        return [
            GDO_State,
            GDO_City,
            GDO_IP2City,
        ]

    def gdo_dependencies(self) -> list:
        return [
            'maps',
            'country',
        ]

    async def gdo_install(self):
        pass

    def gdo_module_config(self) -> list[GDT]:
        return []

    def gdo_user_config(self) -> list[GDT]:
        return []

    def gdo_user_settings(self) -> list[GDT]:
        return []

    def gdo_init(self):
        pass

    def gdo_load_scripts(self, page: 'GDT_Page'):
        self.add_js('js/pygdo-cities.js')
        self.add_css('css/pygdo-cities.css')

    def gdo_init_sidebar(self, page: 'GDT_Page'):
        page._left_bar.add_field(GDT_Link().href(self.href('overview')).text('module_cities'))

