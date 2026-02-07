# Matched Betting Calculator

def matched_bet(back_odds, lay_odds, back_stake, free_bet=False, exchange_commission=0.02, verbose=False):
    """
    back_odds: bookmaker odds (decimal)
    lay_odds: exchange lay odds (decimal)
    back_stake: stake at bookmaker
    exchange_commission: commission on exchange winnings (default 2%)
    """
    if not free_bet:
        # Qualifying loss
        lay_stake = back_stake * back_odds / (1 + (1 - exchange_commission) / (lay_odds - 1))
        pnl = back_stake * (back_odds - 1) - lay_stake
    
    else:
        # profit!!
        lay_stake = back_stake * (back_odds - 1) / (1 + (1 - exchange_commission) / (lay_odds - 1))
        pnl = lay_stake * (1 - exchange_commission) / (lay_odds - 1)

    if verbose:
        print("Back odds", round(back_odds, 2))
        print("Lay odds", round(lay_odds, 2))
        print("Back stake", round(back_stake, 2))
        print("Exchange commission", round(exchange_commission, 2))
        print("Is free bet", free_bet)

    print("Lay stake", round(lay_stake, 2))
    print("PnL", round(pnl, 2))

# For constant free-bet profit, dl_o = (l_o / (b_o - 1)) * db_o


matched_bet(8.61, 2.4, 5, True, 0.0, True)

#charlton vs qpr 2.7, 2.76, -34