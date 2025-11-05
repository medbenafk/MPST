# Moroccan Portfolio Stress Tester (Learning Project)

![Alt text](./screenshots/screenshot1.png "Screenshot 1 of the Moroccan Portfolio Stress Tester in action")
![Alt text](./screenshots/screenshot2.png "Another screenshot the Moroccan Portfolio Stress Tester in action")

A small educational tool I built to deepen my understanding of:  

+ Portfolio construction and risk analysis  
+ Handling real-world financial data (especially in an emerging market like Morocco)  
+ Bridging finance theory with practical Python programming
     

This is not a production-grade system, but a personal learning exercise in quantitative finance and risk management. 
 
## Running It 

```console
$ git clone https://github.com/medbenafk/MPST.git
$ pip install -r requirements.txt 
$ python3 main.py
```

## What It Does 

Simulates a simple Moroccan investor’s portfolio with four assets:
* MASI (Moroccan stock index)
* Local bonds *(approximated with a 5% annual return)*
* Global equities (MSCI World, in USD → converted to MAD)
* Gold (in USD → converted to MAD)
         
* Tests performance during historical stress periods (2007–2023)
* Includes a basic GUI to adjust weights and view results
     
## Tech Stack 

Python (pandas, numpy, tkinter, tkcalendar, matplotlib)  
Manually collected free data (MASI, FX rates, gold, MSCI) from investing.com and finance.yahoo.com  
No external APIs or paid data
 
## Why I Built It 

This project helped me learn: 

- How FX risk impacts foreign assets for MAD-based investors  
- How to handle messy, incomplete financial data  
- How to turn risk concepts (drawdown, scenario analysis) into code

It’s far from perfect. but it taught me a lot. 
 
 
## Final Note 
All feedback is welcome! 
