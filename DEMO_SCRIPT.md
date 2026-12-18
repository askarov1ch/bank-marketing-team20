# Live demo · Team 20

Before class, open the public link 15–30 minutes early. Start the local backup too. Practice with a timer. Use the live browser. Keep the input table in README ready.

## 0:00–0:30 · Almas

Hello. We are DreamTeam from KBTU. I am Almas and this is Kamshat. A bank calls many people. Will a client say yes to a term deposit? Our app gives a Yes or No answer. Our data comes from UCI. It has about 45 thousand records.

## 0:30–1:00 · Kamshat

[Open Model Performance.]

We tried three models. We chose KNN. It looks at five similar clients. Our test accuracy was 88.7 percent. We also checked F1. It helps us see how well we find Yes cases. KNN had the best F1, zero point two nine.

## 1:00–1:30 · Almas

[Open Prediction. Click A. Show age, day and previous contacts. Click Predict.]

This client is 41. The balance is 1,138 euros. There were no calls in earlier campaigns. The answer is No. The Yes score is 20 percent. One of the five similar clients said yes.

## 1:30–2:00 · Kamshat

[Click B. Show the new values. Click Predict.]

Now the client is 42. The balance is 1,205 euros. There were two earlier contacts. The last campaign was a success. The answer is Yes. Four of five said yes. That gives us 80 percent. This is a model score. We cannot promise the client will say yes.

## 2:00–2:30 · Almas

[Open Dataset Insights.]

Only about 12 in 100 clients said yes. Most said no. So a model can get many answers right just by saying no. Here we see another group. After a past success, about 65 in 100 said yes. This is a group result.

## 2:30–3:00 · Kamshat

[Return to Model Performance.]

Our model is easy to explain. We can count the five votes. It found more Yes cases than the other two models. But it found only about 20 out of 100 real buyers. It missed about 80. We need to improve this. Thank you. We are ready for your questions.

## Questions

- Why no duration? We only know the call length after the call.
- What is y? It is the real answer. We keep it out of the form.
- Why scale? Large numbers like balance can count too much in distance.
- What is minus one? There was no earlier campaign contact.
- Why 42 features? We turn categories into columns and add a past contact flag.
- Does the app train again? No. It loads the saved model and scaler.
- Is this the old model file? We rebuilt it with our Week 3 code and data. The four test scores match the report.
- Can we try my values? Yes. [Press Reset, enter the values, click Predict and read the votes.]
