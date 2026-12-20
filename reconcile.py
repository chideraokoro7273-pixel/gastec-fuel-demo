def audit_delivery(
    waybill_liters, tank_before, tank_after, price_per_liter=1250
):
  actual_delivered = tank_after - tank_before
  shortage = waybill_liters - actual_delivered

  print("--- 1. DELIVERY WAYBILL AUDIT ---")
  print(f"Waybill Billed:    {waybill_liters} L")
  print(f"Actual In Tank:    {actual_delivered} L")

  if shortage > 0:
    money_saved = shortage * price_per_liter
    print(f"STATUS:            FLAGGED! Short by {shortage} L")
    print(f"ACTION:            Hold ₦{money_saved:,.2f} from vendor invoice\n")
  else:
    print("STATUS:            APPROVED. Full volume verified.\n")


def audit_partner_shift(
    station_name,
    opening_tank,
    closing_tank,
    pump_sales_liters,
    price_per_liter=1250,
):
  physical_fuel_gone = opening_tank - closing_tank
  unaccounted_loss = physical_fuel_gone - pump_sales_liters

  print(f"--- 2. PARTNER SHIFT AUDIT: {station_name} ---")
  print(f"Physical Fuel Gone:  {physical_fuel_gone} L")
  print(f"Recorded Pump Sales: {pump_sales_liters} L")

  if unaccounted_loss > 15:
    loss_value = unaccounted_loss * price_per_liter
    print(
        f"STATUS:              THEFT / OFF-BOOK SALES DETECTED!"
        f" ({unaccounted_loss} L missing)"
    )
    print(
        f"ACTION:              Deduct ₦{loss_value:,.2f} from partner station"
        " settlement\n"
    )
  else:
    print("STATUS:              RECONCILED. Tank matches pump sales.\n")


def audit_station_generator(
    station_name,
    gen_start_liters,
    gen_end_liters,
    run_hours,
    expected_burn_per_hour=18,
    price_per_liter=1250,
):
  liters_burned = gen_start_liters - gen_end_liters
  total_expense = liters_burned * price_per_liter
  actual_burn_rate = liters_burned / run_hours if run_hours > 0 else 0
  cost_per_hour = total_expense / run_hours if run_hours > 0 else 0

  print(f"--- 3. STATION GENERATOR EXPENSE: {station_name} ---")
  print(f"Run Time:          {run_hours} hrs")
  print(
      f"Fuel Burned:       {liters_burned} L (Rate: {actual_burn_rate:.1f}"
      " L/hr)"
  )
  print(f"Total Diesel Cost: ₦{total_expense:,.2f} (₦{cost_per_hour:,.2f}/hr)")

  if actual_burn_rate > (expected_burn_per_hour * 1.15):
    print(
        "STATUS:            ABNORMAL BURN! Possible siphoning or engine"
        " fault.\n"
    )
  else:
    print("STATUS:            NORMAL. Logged to daily operating expense.\n")


# --- RUN ALL THREE AUDITS ---
audit_delivery(waybill_liters=5000, tank_before=1000, tank_after=5750)

audit_partner_shift(
    station_name="GASTEC Lekki Partner #01",
    opening_tank=5750,
    closing_tank=4500,
    pump_sales_liters=1100,
)

audit_station_generator(
    station_name="GASTEC Lekki Partner #01",
    gen_start_liters=400,
    gen_end_liters=180,  # 220 L burned
    run_hours=10,  # 22 L/hr vs 18 L/hr normal baseline
)