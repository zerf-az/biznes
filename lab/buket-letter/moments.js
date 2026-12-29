/* Each vignette fits the existing Buket editor. The images are demo scenery only. */
const moments = {
 tea: {pic:'cay', to:'Nərgiz', by:'Leyla',
   az:['İmtahandan əvvəl','Ana, çayımız soyudu.','Sən məni tələsdirmədin.','O beş dəqiqəni unutmuram.'],
   ru:['Перед экзаменом','Мам, наш чай остыл.','Ты не стала меня торопить.','Помню те пять минут.'],
   en:['Before my exam','Mum, our tea went cold.','You never told me to hurry.','I still have those five minutes.']},
 sea: {pic:'deniz',to:'Leyla',by:'Orxan',
   az:['Bakı bulvarı','İki avtobusu buraxdım.','Sən də.','Bir az da yanaşı gedək deyə.'],
   ru:['Бакинский бульвар','Я пропустил два автобуса.','Ты тоже.','Чтобы ещё пройтись вдвоём.'],
   en:['Baku Boulevard','I let two buses go by.','So did you.','Just to walk a little longer.']},
 book:{pic:'kitab',to:'Aylin',by:'Nigar',
   az:['Səhifə 47','Kitabını qaytarıram.','47-ci səhifəni aç.','Kənarda sənə cavab yazdım.'],
   ru:['Страница 47','Возвращаю тебе книгу.','Открой страницу 47.','Я ответила тебе на полях.'],
   en:['Page 47','Here’s your book back.','Turn to page 47.','I wrote back in the margin.']}
};
const words = {
 az:['Bu güllərin arasında','sənə bir məktub var.','Məktubu aç','göndərir','Yenidən aç','Nümunə','Nümunəni dəyiş','Kimə','Kimdən','Harada idiniz?','Nə oldu?','O nə etdi?','Nə demək istəyirsən?','Öz sözlərinlə bax','Bağla','Yalnız sınaq üçün uydurma ad və mətn yaz. Dəyişiklik yalnız bu səhifədə görünür. QR dəyişmir.','Üç sətri köçür','Sətirlər köçürüldü','Zərf-də Buket nümunəsi','Sətirləri ayrıca daxil et. Heç nə göndərilmir.','Dili dəyiş','Başqa nümunə','Zərfi yenidən aç','Mətn boş ola bilməz.','Sözlərini seç və köçür.','Dəyişikliklər dil və ya nümunə dəyişəndə silinəcək. Davam edək?','Qaralama','Sənin üçün','Əvvələ qayıt'],
 ru:['Среди этих цветов','письмо для тебя.','Открыть письмо','от','Открыть заново','Пример','Изменить пример','Кому','От кого','Где вы были?','Что случилось?','Что сделал человек?','Что хочешь сказать?','Посмотреть свои строки','Закрыть','Для проверки используй вымышленные данные. Правки видны только на этой странице. QR не меняется.','Скопировать три строки','Строки скопированы','К примеру Buket на Zərf','Введи строки в редакторе отдельно. Ничего не отправляется.','Выбор языка','Другой пример','Открыть конверт снова','Заполни строку.','Выдели и скопируй текст.','При смене языка или примера правки исчезнут. Продолжить?','Черновик','Для тебя','Вернуться к конверту'],
 en:['Tucked in these flowers,','a letter for you.','Open the letter','from','Open again','Sample','Edit sample','To','From','Where were you?','What happened?','What did they do?','What do you want to say?','Preview my words','Close','Use fictional details only. Edits stay on this page. They do not change the QR code.','Copy three lines','Lines copied','Open Buket on Zərf','Enter each line separately in the editor. Nothing is sent.','Language','Another sample','Open the envelope again','Please fill in this line.','Select and copy the text.','Changing language or sample clears your edits. Continue?','Draft','For you','Back to the envelope']
};
