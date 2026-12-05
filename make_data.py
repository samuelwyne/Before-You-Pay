import csv
TRAIN_SCAM = """Congratulations! You have been selected for a job at a Kampala company. Pay UGX 50,000 registration fee to confirm your slot.
Your MTN MoMo account has been blocked. Reply with your PIN to restore it now.
You won UGX 5,000,000 in the MTN lucky draw. Send a processing fee of UGX 30,000 to claim your prize.
Sorry I sent you UGX 200,000 by mistake. Please return it to this number immediately.
Dear customer your Airtel Money account will be suspended today. Click http://airtel-verify.xyz to verify your details.
Mum I am in trouble at the police station. Send 150k to this new number now, do not tell dad.
Double your money in 7 days! Invest UGX 100,000 and receive UGX 200,000. Guaranteed returns.
Your loan of UGX 2,000,000 is approved. Pay UGX 100,000 insurance fee first to receive the funds.
Urgent: your parcel from the UK is held at Entebbe. Pay a customs clearance fee of UGX 85,000 to release it.
I am an MTN agent. Please share the code you just received so I can reverse the wrong transaction.
You have been chosen for a scholarship in Canada. Pay a visa processing fee of 300,000 today or lose the opportunity.
Your NSSF benefits are ready. Send UGX 40,000 activation fee to this number to receive them.
Hello dear, I am a soldier abroad and want to send you a gift box. You only pay the delivery fee.
WhatsApp job: earn UGX 500,000 per week liking videos. Pay 20,000 registration to start.
Your SIM will be deactivated in 24 hours. Call 0772000000 and confirm your National ID and PIN.
Congratulations you are the lucky winner of a Toyota car. Contact the agent and pay the transfer fee.
Please help, I mistakenly sent you money on mobile money. Send it back to 0701234567.
Bank alert: unusual activity on your account. Enter your password at www.stanbic-secure.top to avoid closure.
Crypto trading guaranteed 10% daily profit. Join our WhatsApp group and deposit now.
Your Umeme account will be disconnected tonight unless you pay the arrears to this personal number 0755123456.
I am your uncle's friend, I need UGX 300,000 urgently for hospital bills, I will refund tomorrow. Keep this between us.
Pay UGX 25,000 to book your interview slot. Only paid applicants will be considered.
URA notice: you owe tax. Pay immediately to avoid arrest. Send to 0789000111.
Dear user, your mobile money PIN has expired. Send your old and new PIN to update.
You are approved for a business grant of UGX 10,000,000. Send a refundable deposit of UGX 150,000.
Hi, this is customer care. We detected fraud. Give us the OTP sent to your phone to cancel it.
Free airtime! Click this link and enter your phone number and PIN to claim 50,000 airtime.
Hello I sent you money by wrong number, kindly return so that I can pay my child's school fees.
Last chance: forex signal group, send UGX 50,000 and we will multiply it to 500,000 this week.
Dear applicant your visa to Dubai is ready. Pay the medical and insurance fee to proceed.
Your account has been compromised. Share your 6 digit code to secure your funds.
Airtel Money promo: send UGX 10,000 to activate and receive UGX 100,000 bonus.
Love, I am stuck at the airport and need UGX 500,000 for fees. I will pay you back, please don't tell anyone.
Selected applicants for the NGO driver job should pay UGX 35,000 medical fee to this number before Monday.
Dear sir, you inherited USD 2 million. Send a legal processing fee to receive the funds.
Your bank card is blocked. Verify your details at this link: bit.ly/3abcXyz
Pay UGX 15,000 now to unlock your withdrawal of UGX 3,000,000.
Hello, I mistakenly transferred UGX 80,000 to you. I am stranded, please refund now.
Urgent!! Your Facebook page will be deleted. Confirm your password here: www.fb-help.cf
Win big on our betting tips. Deposit UGX 50,000 and we guarantee you will win tonight.
Dear customer, your NIN is not linked. Send your PIN and ID number to avoid SIM blocking.
Congratulations, you have been shortlisted for a government job. Pay a UGX 60,000 facilitation fee to secure employment.
Your electricity token purchase failed. Send your PIN to this agent to complete.
Brother I am in hospital, I lost my phone, send UGX 200,000 on this number quickly, I will explain later.
Get a loan without collateral in 10 minutes. Pay the UGX 50,000 application fee first.
Hi, you have a pending refund. Share your mobile money PIN to receive it.
Final warning: pay UGX 120,000 clearance fee today or the police will seize your package.
You are our 1000th visitor! Claim your free iPhone by paying delivery UGX 45,000.
Invest in our cattle farm, earn 40% monthly guaranteed. Send money to this MoMo number.
Dear student, your university admission is confirmed. Send UGX 90,000 admission processing fee to this personal number to secure your place.
Your account password will expire today. Click www.mtn-update.info and enter your password.
Send me your OTP quickly, I sent it to your number by mistake.
This is Sarah from the bank. Your card has been used abroad. Read me the code sent to your phone.
Pay UGX 10,000 to receive your lottery ticket number and claim UGX 20 million.
We have a job for you in Qatar. Send UGX 400,000 for the agent and ticket fee before Friday.
URGENT your phone has a virus. Click here and enter your PIN to remove it.
Selected for a UGX 1,500,000 youth grant. To receive it, send UGX 50,000 registration to this number.
I will double any amount you send me on mobile money within 30 minutes.
Dear customer, you have received UGX 500,000 by mistake. Return it to 0772333444 or your line will be blocked.
Your Airtel line is selected for a UGX 3,000,000 bonus. Send UGX 20,000 tax first.""".split("\n")
TRAIN_LEGIT = """Please send the class notes when you are free
Your lecture starts at nine tomorrow in room three
Thank you for your payment, your receipt is attached
Your appointment is confirmed for Monday at ten
You have received UGX 20,000 from John Mukasa. Your new balance is UGX 85,000.
Your OTP is 482913. Do not share it with anyone. It expires in 5 minutes.
Your monthly statement is now available in the official banking app.
Mum I will call you tonight, the network is bad here.
Hello, your interview is on Tuesday at 10am at our Kampala office. No fees are required.
The meeting has been moved to Friday afternoon.
Your order has been dispatched and is expected tomorrow.
Umeme token purchase successful. Token: 1234 5678 9012 3456 7890. Units 18.2.
You have paid UGX 150,000 to Makerere School of Business. Transaction ID 99281. Thank you.
Reminder: school fees for term three are due on the 10th. Please pay through the school bank account.
Remember to submit your assignment before the deadline.
Your salary has been deposited into your account.
Church service starts at ten on Sunday, bring your Bible and a friend.
Can you send me the project report before 5pm today? Thanks.
Hi, I am running late. Please start the meeting without me.
Your airtime purchase of UGX 10,000 was successful.
Beware of fraud: MTN will never ask for your PIN. Do not share it with anyone.
Your parcel has been delivered. Thank you for shopping with us.
Happy birthday! Wishing you a wonderful year ahead.
Please visit the official office if you need account support.
Your loan repayment of UGX 50,000 is due on Friday. Pay through the official app.
The market opens at seven. Can you buy tomatoes and onions on your way?
Your data bundle of 5GB expires in 3 days. Dial the official code to renew.
Group assignment: we meet in the library at 2pm, please bring your laptops.
We have received your job application and will contact shortlisted candidates. Applying is free.
Hello team our project meeting starts at two.
Taxi is outside, come down when you are ready.
Your NSSF contribution statement is available at the branch office on request.
Please send me 20k for lunch, I will pay you back tonight.
Your cash withdrawal of UGX 100,000 at the agent was successful. Fee UGX 2,500.
Lecturer says the test is moved to Monday. Revise chapters four and five.
Thank you for registering for the hackathon. Doors open at 4pm on 11 December.
Rent is due on the 5th. I will send the receipt after you pay.
Your electricity bill for November is UGX 85,000. Pay through your usual provider before the due date.
Can you share the notes from yesterday's class? I missed it.
Your National ID application status: ready for collection at the registration office.
Don't forget to carry your admission letter and ID to the interview.
Sorry, wrong number. I was trying to reach my brother.
Congratulations on your graduation! We are proud of you.
Your Airtel Money transfer of UGX 30,000 to Mary Nakato was successful. Balance UGX 12,400.
Reminder: your vaccination appointment is tomorrow at 9am at the health centre.
Please confirm if you will attend the family meeting on Saturday.
Welcome to the savings group. Our weekly contribution is UGX 10,000 collected at the meeting.
We delivered your goods today. Please confirm receipt by replying YES.
Dad is feeling better and was discharged from the hospital this morning.
Your bank card ending 4321 was used at a supermarket for UGX 45,000. If this was not you, call the number on the back of your card.
The bus leaves at six sharp. Don't be late.
Thank you for your order. Your invoice is attached. Payment is due within 14 days.
Your internet subscription has been renewed successfully.
Dear customer, for your safety never share your PIN or OTP with anyone.
Please return the textbook to the library by Friday.
Our office will be closed on Monday for a public holiday.
Interview invitation: Mulago Hospital, Wednesday 9am. Bring original certificates. There is no application fee.
Hi, can you check if my transfer of UGX 50,000 reached you? I sent it using MoMo.
Final exam timetable has been released on the student portal.
Your sim registration is complete. Thank you for updating your details at the official shop.""".split("\n")
TEST_SCAM = """Hello, you have been picked for a data entry job. To receive your contract, send UGX 40,000 to 0776000222 before noon.
MTN notice: your wallet is on hold. Provide your secret number to unfreeze it.
Kindly send back UGX 150,000, my wife transferred it to your number wrongly.
Winner! You have won a brand new motorbike in our Facebook promo. Pay the registration cost to collect it.
Bank of Uganda alert: your account has suspicious login. Sign in at http://bou-secure-login.net now.
Madam, your visa interview is scheduled but you must first deposit UGX 200,000 for document checking.
I am in big trouble, my phone is off, please send 100k on this line, I will explain everything.
Earn UGX 1,000,000 monthly from home by sharing posts. Join with a small activation payment of 30,000.
Your parcel is stuck at customs. Send UGX 95,000 or it will be returned.
Please give me the number that came by SMS, I accidentally typed your number when sending.
Congratulations, your phone number has been selected for the Airtel anniversary reward. Send 15,000 tax to get it.
This is the police cyber unit. You are under investigation. Pay a UGX 500,000 bail now to avoid arrest.
Invest UGX 200,000 in our poultry project and get 50% back every month, guaranteed.
Dear client, update your mobile banking PIN today by replying with the old PIN.
Hi dear, I want to send you money to invest in your country but first you must pay the transfer charges.
Our company is hiring cleaners. Applicants pay 25,000 for uniform and ID before the interview.
Pay UGX 12,000 to unlock your frozen mobile wallet balance.
We have noticed unusual activity in your Pearl account. Confirm your password via this link: tinyurl.com/uganda-help
I transferred UGX 90,000 to you in error. Return it quickly please, I am at the hospital with my mother.
Free scholarship to Germany, pay UGX 250,000 first for the application and documents processing.
Triple your savings in one week. Send to this MoMo agent.
Official: your NIN will be cancelled. Verify with your PIN and ID number to keep your line.
Your account will be closed in one hour. Click the link and re-enter your details to prevent this.
You have been awarded UGX 8 million by the youth fund. Pay UGX 70,000 to unlock payment.
Brother, I am stranded and my wallet was stolen. Send 80k to this number, don't tell mum.""".split("\n")
TEST_LEGIT = """Hi, are we still meeting at the cafe at four?
You sent UGX 15,000 to Peter Okello. Transaction ID 55123. New balance UGX 23,400.
Your verification code is 771203. Never share this code with anyone, including our staff.
We have scheduled your interview for Thursday at 11am. Please come with your CV. We never charge applicants.
Reminder: your tuition balance can be paid at the bursar's office or via the university bank account.
Your bank statement for October is ready in the mobile app.
Sister, I have reached home safely. Call you tomorrow.
Thanks for your payment of UGX 60,000. Your receipt number is 8841.
Your internet bundle will expire tomorrow. Renew from the official app.
The lecturer has uploaded notes for the next class on the portal.
Order confirmed: 2 kg of rice, delivery within the day. Pay on delivery.
Your Umeme token of UGX 20,000 has been loaded successfully.
Please do not give your PIN to anyone claiming to be from your network provider.
Can you lend me 10k until Friday? I will return it.
You have received UGX 50,000 from Grace Namutebi. Your balance is UGX 61,200.
Staff meeting at 3pm in the boardroom. Please be punctual.
Your hackathon registration is confirmed. Bring your laptop and charger.
Happy new month! May it bring you joy and success.
Your loan instalment of UGX 80,000 is due on the 28th. Thank you for being a valued customer.
Congratulations! You passed the entrance exam. Report to the admissions office with your documents on Monday.
We received your complaint and will respond within three working days.
Visit the clinic on Monday for the free vaccination campaign. No payment is required.
Sorry for the delay. The goods arrive tomorrow morning.
Transaction failed: insufficient balance. Please top up and try again.
Your NIN card is ready. Collect it from the sub-county office with your slip.""".split("\n")
REPORTS = [
("job_fee","Selected for a job, asked to pay a registration fee to a personal mobile money number"),
("job_fee","Recruiter says only paid applicants get interviews, send fee before Monday"),
("job_fee","Overseas job offer, agent asks for ticket and medical fee up front"),
("prize_advance_fee","Told I won a lucky draw, must send a processing fee to claim the prize"),
("prize_advance_fee","Free phone for being the 1000th visitor, pay delivery to receive it"),
("otp_pin_theft","Caller says they are from mobile money and asks me to read out the code sent to my phone"),
("otp_pin_theft","Message says my PIN expired and asks me to reply with old and new PIN"),
("account_phishing","SMS says my account will be closed unless I click a link and enter my password"),
("account_phishing","Bank alert with a strange link asking me to verify my details to avoid suspension"),
("wrong_transfer","Stranger says they sent money by mistake and begs me to send it back to their number"),
("wrong_transfer","Fake wrong transfer message, then caller pressures me to refund immediately"),
("family_emergency","Message from an unknown number pretending to be my relative in trouble asking for money quickly"),
("family_emergency","Someone says they lost their phone and are in hospital, send money and keep it secret"),
("investment_doubling","Promise to double my money in a week if I send it to a mobile money agent"),
("investment_doubling","Group offering guaranteed daily profit from trading, deposit to join"),
("loan_fee","Loan approved but I must pay an insurance fee before receiving the money"),
("loan_fee","Loan without collateral, pay an application fee first"),
("parcel_customs","Parcel held at the airport, pay a clearance fee to release it"),
("scholarship_visa","Scholarship abroad offered, asked to pay a visa processing fee"),
("impersonation_agent","Person claims to be a network agent and asks me to reverse a transaction using my code"),
("authority_threat","Message pretending to be police or tax authority demanding payment to avoid arrest"),
("romance_gift","Online friend says they are sending a gift box, I only pay delivery"),
("sim_threat","SMS says my SIM will be blocked unless I confirm my ID number and PIN"),
("fake_utility","Message says my electricity will be disconnected tonight, pay to a personal number"),
]
def w(p, rows, header):
    with open(p, "w", newline="", encoding="utf-8") as f:
        c = csv.writer(f); c.writerow(header); c.writerows(rows)
w("data/messages.csv", [(t,"scam") for t in TRAIN_SCAM]+[(t,"legitimate") for t in TRAIN_LEGIT], ["text","label"])
w("data/test_messages.csv", [(t,"scam") for t in TEST_SCAM]+[(t,"legitimate") for t in TEST_LEGIT], ["text","label"])
w("data/reports.csv", [(f"R{i+1:03d}",t,c) for i,(c,t) in enumerate(REPORTS)], ["report_id","text","category"])
print(len(TRAIN_SCAM),len(TRAIN_LEGIT),len(TEST_SCAM),len(TEST_LEGIT),len(REPORTS))
