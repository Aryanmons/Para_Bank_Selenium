from poms.register import RegisterPage
from poms.open_acc import OpenAccountPage
from poms.transfer import TransferPage
from poms.account_over import AccountOverviewPage

from generic_utility.excel_utility import read_excel


data = read_excel()


def test_case1(setup):

    rp = RegisterPage(setup)
    op = OpenAccountPage(setup)
    tp = TransferPage(setup)
    ap = AccountOverviewPage(setup)

    rp.open_register()

    rp.fill_form(data)

    rp.submit()

    rp.logout()

    rp.login(data)

    op.open_new_account()
    op.select_account()
    op.create_account()

    tp.transfer_money()

    ap.open_overview()
    ap.logout()