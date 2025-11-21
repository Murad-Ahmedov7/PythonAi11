
# ilk 15 deq sual cavab

#Decision Tree and Rf

# import pandas as pd
# from sklearn.ensemble import RandomForestRegressor
# from sklearn.tree import DecisionTreeRegressor
# from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
# from sklearn.model_selection import train_test_split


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





# Decision Tree Terminləri

# 1)Root Node (Kök Düyün)

# Ağacın başlanğıc nöqtəsi

# Bütün məlumatlar buradan bölünməyə başlayır

# Məsələn: “Rəngi qırmızıdır?” sualı root node ola bilər



# 2)Decision Node (Qərar Düyünü / Daxili Düyün)

# Kökdən sonra gələn və məlumatı bölən düyünlər

# Hər bir düyün müəyyən xüsusiyyətə görə qruplar yaradır

# Məsələn: “Yumşaqdır?” sualı decision node ola bilər

# Leaf Node (Yarpaqlar / Son Düyün)

# Ağacın nəticə verdiyi düyünlər




# 3) Leaf node-da artıq proqnoz və ya nəticə var, yeni qərar verilmir

# Məsələn: “Alma”, “Banan”, “Kivi” leaf node-dur



# 4)Subtree (Alt Ağac)

# Decision node-dan başlayan və leaf node ilə bitən ağacın kiçik hissəsi

# Hər decision node öz subtree-inə malikdir

# Başqa sözlə, subtree ağacın bir kiçik hissəsi, özü də kiçik bir ağacdır



# 5)Entropy (Entropiya)

# Dataset-dəki qarışıqlıq və qeyri-müəyyənlik səviyyəsini ölçən göstərici

# Dataset tam qarışıqdırsa → entropy yüksək

# Dataset tam təmizdirsə → entropy = 0


# 6)Information Gain (Məlumat Qazancı / IG)


# IG=Entropy(S)−Weighted Entropy of subgroup

# IG=0.881−0.583≈0.29


# ✅ Nəticə: Decision Tree tətbiqindən sonra qarışıqlıq azaldı

# Başlanğıc qarışıqlıq = 0.881

# Bölmədən sonra = 0.583

# Fərq = 0.298 → bu bölmə ilə məlumat daha “təmiz” oldu

# 4️⃣ Sadə desək

# Başlanğıc qarışıqlıq: dataset qarışıqdır, proqnoz qeyri-müəyyəndir

# Decision Tree tətbiq etdikdən sonra: məlumat xüsusiyyətlərə görə qruplara ayrılır, qarışıqlıq azalır, nəticələr daha dəqiq olur



# Decision Tree — verilənləri xüsusiyyətlərinə görə ardıcıl olaraq bölən və nəticədə qərar verən ağac strukturu olan bir məşhur nəzarətli öyrənmə (supervised learning) üsuludur.



#Random Forest Tree

# Random Forest — çoxlu Decision Tree-lərin (Qərar Ağacları) birləşməsidir.

# Tək ağac = Decision Tree

# Bir neçə ağacın birlikdə işləməsi = Random Forest


rf=RandomForestRegressor(
#     n_estimators=400,
#     max_depth=4,
#     min_samples_split=4,
#     n_jobs=-1,
#     random_state=42
# )
