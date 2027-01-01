# -*- coding: utf-8 -*-
from . import controllers
from . import models
from . import wizard


# Set up once, on install only: an upgrade never touches packages or settings ISD changed
DEFAULT_PACKAGES = [
    ('Credit Starter', 2000, 500000),
    ('Credit Premier', 4000, 850000),
    ('Credit Extra', 10000, 2200000),
]
DEFAULT_WARNING_THRESHOLD = 500


def post_init_hook(env):
    Package = env['isd.credit.package'].with_context(active_test=False)
    vnd = env.ref('base.VND', raise_if_not_found=False)
    if vnd and not Package.search_count([]):
        Package.create([{'name': name, 'credits': credits, 'price': price, 'currency_id': vnd.id,
                         'sequence': index * 10}
                        for index, (name, credits, price) in enumerate(DEFAULT_PACKAGES, 1)])
    params = env['ir.config_parameter'].sudo()
    if not params.get_param('isd_credit_app.warning_threshold'):
        params.set_param('isd_credit_app.warning_threshold', DEFAULT_WARNING_THRESHOLD)
