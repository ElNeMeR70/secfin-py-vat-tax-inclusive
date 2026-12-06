"""secfin-py-vat-tax-inclusive — Bi-directional tax-exclusive <-> tax-inclusive VAT & withholding invoice calculator."""
def extract_vat(gross_cents, vat_pct=14.0):
    net = round(gross_cents / (1.0 + vat_pct / 100.0))
    return {'net_cents': net, 'vat_cents': gross_cents - net}
