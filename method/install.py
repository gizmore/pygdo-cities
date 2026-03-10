from gdo.form.MethodForm import MethodForm
from gdo.cities.Install import Install


class install(MethodForm):

    def gdo_user_permission(self) -> str | None:
        return 'admin'

    def gdo_transactional(self) -> bool:
        return False

    def form_submitted(self):
        Install.now()
        return self.msg('msg_ip2c_installed')
