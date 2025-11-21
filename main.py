
# ilk 15 deq sual cavab

#Decision Tree and Rf

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
from sklearn.model_selection import train_test_split


# df=pd.read_excel("houses_extended.xlsx")

# df['HasParking']=df['HasParking'].map({'Yes':1,'No':0})
# X=df[['Area_m2','Rooms','Floor']]
# y=df['Price_AZN']


# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)


# model=DecisionTreeRegressor(
#      criterion='squared_error',# gini , entropy , poisson   criterion — hansı ölçü ilə qərar düyünlərini böləcəyimizi seçən meyardır.
#      min_samples_split=4,
#      max_depth=5,
#      random_state=42
#  )
# model.fit(X_train,y_train)
# y_pred=model.predict(X_test)

# mse=mean_squared_error(y_test,y_pred)
# mae=mean_absolute_error(y_test,y_pred)
# r2=r2_score(y_test,y_pred)
# print("DECISION TREE MSE : ",mse)
# print("DECISION TREE MAE : ",mae)
# print("DECISION TREE R Score : ",r2)



# import matplotlib.pyplot as plt
# importance=(pd.Series(model.feature_importances_,index=X.columns))
# importance.sort_values(ascending=False).plot(kind='barh',color='teal')
# plt.title('Feature Importance')
# plt.show()





# # Decision Tree Terminləri

# # 1)Root Node (Kök Düyün)

# # Ağacın başlanğıc nöqtəsi

# # Bütün məlumatlar buradan bölünməyə başlayır

# # Məsələn: “Rəngi qırmızıdır?” sualı root node ola bilər



# # 2)Decision Node (Qərar Düyünü / Daxili Düyün)

# # Kökdən sonra gələn və məlumatı bölən düyünlər

# # Hər bir düyün müəyyən xüsusiyyətə görə qruplar yaradır

# # Məsələn: “Yumşaqdır?” sualı decision node ola bilər

# # Leaf Node (Yarpaqlar / Son Düyün)

# # Ağacın nəticə verdiyi düyünlər




# # 3) Leaf node-da artıq proqnoz və ya nəticə var, yeni qərar verilmir

# # Məsələn: “Alma”, “Banan”, “Kivi” leaf node-dur



# # 4)Subtree (Alt Ağac)

# # Decision node-dan başlayan və leaf node ilə bitən ağacın kiçik hissəsi

# # Hər decision node öz subtree-inə malikdir

# # Başqa sözlə, subtree ağacın bir kiçik hissəsi, özü də kiçik bir ağacdır



# # 5)Entropy (Entropiya)

# # Dataset-dəki qarışıqlıq və qeyri-müəyyənlik səviyyəsini ölçən göstərici

# # Dataset tam qarışıqdırsa → entropy yüksək

# # Dataset tam təmizdirsə → entropy = 0


# # 6)Information Gain (Məlumat Qazancı / IG)


# # IG=Entropy(S)−Weighted Entropy of subgroup

# # IG=0.881−0.583≈0.29


# # ✅ Nəticə: Decision Tree tətbiqindən sonra qarışıqlıq azaldı

# # Başlanğıc qarışıqlıq = 0.881

# # Bölmədən sonra = 0.583

# # Fərq = 0.298 → bu bölmə ilə məlumat daha “təmiz” oldu

# # 4️⃣ Sadə desək

# # Başlanğıc qarışıqlıq: dataset qarışıqdır, proqnoz qeyri-müəyyəndir

# # Decision Tree tətbiq etdikdən sonra: məlumat xüsusiyyətlərə görə qruplara ayrılır, qarışıqlıq azalır, nəticələr daha dəqiq olur



# # Decision Tree — verilənləri xüsusiyyətlərinə görə ardıcıl olaraq bölən və nəticədə qərar verən ağac strukturu olan bir məşhur nəzarətli öyrənmə (supervised learning) üsuludur.



# #Random Forest Tree

# # Random Forest — çoxlu Decision Tree-lərin (Qərar Ağacları) birləşməsidir.

# # Tək ağac = Decision Tree

# # Bir neçə ağacın birlikdə işləməsi = Random Forest


# rf=RandomForestRegressor(
#     n_estimators=400,
#     max_depth=4,
#     min_samples_split=4,
#     n_jobs=-1,
#     random_state=42
# )

# # 🌲 RandomForestRegressor Parametrlərinin TƏRİFLƏRİ
# # 1️⃣ n_estimators

# # Tərif:
# # ➡ Random Forest-in içində qurulacaq decision tree-lərin sayı.

# # Sənin dəyərin: 400
# # Yəni model 400 ağac yaradacaq.

# # 2️⃣ max_depth

# # Tərif:
# # ➡ Hər decision tree-nin icazə verilən maksimum dərinliyi (neçə səviyyə enə biləcəyi).

# # Sənin dəyərin: 4
# # Yəni hər ağac maksimum 4 səviyyə olacaq.

# # 3️⃣ min_samples_split

# # Tərif:
# # ➡ Bir node-un iki yerə bölünməsi üçün minimum lazım olan sample sayı.

# # Sənin dəyərin: 4
# # Node içində 4-dən az sample varsa, bölünməyəcək.

# # 4️⃣ n_jobs

# # Tərif:
# # ➡ Modelin train zamanı istifadə edəcəyi CPU nüvələrinin sayı.

# # Sənin dəyərin: -1
# # Bu deməkdir: bütün CPU nüvələrini istifadə et → maksimum sürət.

# # 5️⃣ random_state

# # Tərif:
# # ➡ Bütün random prosesləri (data seçimi, feature seçimi, split-lər) sabitləşdirən toxum (seed).

# # Sənin dəyərin: 42
# # Yəni model hər dəfə eyni nəticəni verəcək.

# # ✨ QISA XÜLASƏ
# # Parametr	Tərif
# # n_estimators	Ağacların sayı
# # max_depth	Ağacın maksimum dərinliyi
# # min_samples_split	Split üçün lazım olan minimum sample
# # n_jobs	CPU sayı (paralelləşmə)
# # random_state	Nəticəni sabit saxlamaq üçün random toxum



# # ✔ NƏTİCƏ (super sadə)

# # Random Forest = çox decision tree → səhvləri ortalaşdırır → daha güclü model yaradır.

# # Bu səbəbdən istifadə edirik:

# # ✓ daha stabil
# # ✓ daha dəqiq
# # ✓ daha az overfitting
# # ✓ daha etibarlı
# # ✓ daha güclü nəticə



# rf.fit(X_train,y_train)
# y_pred_rf=rf.predict(X_test)
# mse_rf=mean_squared_error(y_test,y_pred_rf)
# mae_rf=mean_absolute_error(y_test,y_pred_rf)
# r2_rf=r2_score(y_test,y_pred_rf)
# print("Random Forest TREE MSE : ",mse_rf)
# print("Random Forest TREE MAE : ",mae_rf)
# print("Random Forest TREE R Score : ",r2_rf)






df=pd.read_excel("car_sales_1000.xlsx")
df["EngineSize_L"].fillna(df["EngineSize_L"].median(),inplace=True)
df["Mileage_km"].fillna(df["Mileage_km"].median(),inplace=True)
df["ModelYear"].fillna(df["ModelYear"].mode()[0],inplace=True)
df["FuelType"].fillna(df["FuelType"].mode()[0],inplace=True)


q_high=df["Price_AZN"].quantile(0.99)
df=df[df["Price_AZN"]< q_high]


from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer


X=df[["Brand","ModelYear","EngineSize_L","Mileage_km","FuelType","Transmission"]]
y=df["Price_AZN"]


cat_cols=["Brand","FuelType","Transmission"]
num_cols=["ModelYear","EngineSize_L","Mileage_km"]


preprocessor=ColumnTransformer([
   ("cat",OneHotEncoder(handle_unknown="ignore"),cat_cols),
],remainder="passthrough")


X_processed = preprocessor.fit_transform(X)


X_train, X_test, y_train, y_test = train_test_split(X_processed, y, test_size=0.2, random_state=42)


tree = DecisionTreeRegressor(max_depth=5,min_samples_split=4,random_state=42)
tree.fit(X_train,y_train)
y_pred = tree.predict(X_test)


mae = mean_absolute_error(y_test,y_pred)
r2 = r2_score(y_test,y_pred)
mse=mean_squared_error(y_test,y_pred)
print(mae)
print(mse)
print(r2)



rf=RandomForestRegressor(n_estimators=200,max_depth=8,min_samples_split=4,n_jobs=-1,random_state=42)
rf.fit(X_train,y_train)
y_pred_rf= rf.predict(X_test)
mae = mean_absolute_error(y_test,y_pred_rf)
r2 = r2_score(y_test,y_pred_rf)
mse=mean_squared_error(y_test,y_pred_rf)
print(mae)
print(mse)
print(r2)



new_car=pd.DataFrame({
   "Brand":["Toyota"],
   "ModelYear":[2025],
   "EngineSize_L":[4.8],
   "Mileage_km":[169788],
   "FuelType":["Hybrid"],
   "Transmission":["Manual"],
})


new_car_proc=preprocessor.transform(new_car)


pred_price=rf.predict(new_car_proc)
print("Price : ",pred_price)