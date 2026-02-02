from .validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
import logging

logger = logging.getLogger("trading_bot")

def execute_order(client, symbol, side, order_type, quantity, price=None, stop_price=None, skip_confirm=False):
    """
    Orchestrates the order execution: validation, summary, API call, and result display.
    """
    try:
        # 1. Validation
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        o_type = validate_order_type(order_type)
        qty = validate_quantity(quantity)
        px = validate_price(price, o_type)
        # Simple stop price check if needed, or let client handle specific logic
        sp = None
        if stop_price:
             try:
                 sp = float(stop_price)
                 if sp <= 0: raise ValueError
             except:
                 raise ValueError("Stop Price must be positive.")

        # 2. Summary
        print("\n--- Order Summary ---")
        print(f"Symbol:     {symbol}")
        print(f"Side:       {side}")
        print(f"Type:       {o_type}")
        print(f"Quantity:   {qty}")
        if px:
            print(f"Price:      {px}")
        if sp:
            print(f"Stop Price: {sp}")
        print("---------------------")

        if not skip_confirm:
            confirm = input("Proceed? (y/n): ") # Bonus: Interactive confirmation? 
            if confirm.lower() != 'y':
                print("Operation cancelled.")
                return

        logger.info(f"Placing order: {side} {qty} {symbol} @ {o_type}")

        # 3. Execution
        response = client.place_order(symbol, side, o_type, qty, px, sp)

        # 4. output
        print("\n✅ Order Successful!")
        print(f"Order ID:      {response.get('orderId')}")
        print(f"Status:        {response.get('status')}")
        print(f"Executed Qty:  {response.get('executedQty')}")
        print(f"Avg Price:     {response.get('avgPrice', 'N/A')}")
        
        logger.info(f"Order success: {response.get('orderId')}")
        return response

    except ValueError as ve:
        error_msg = f"Validation Error: {ve}"
        print(f"\n❌ {error_msg}")
        logger.warning(error_msg)
    except Exception as e:
        error_msg = f"Order Failed: {e}"
        print(f"\n❌ {error_msg}")
        logger.error(error_msg)
