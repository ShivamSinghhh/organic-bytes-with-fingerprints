class User:
    def __init__(self, name, user_id):
        print("new user being created..")
        self.user_id = user_id
        self.name = name
        self.followers = 0
        self.following = 0

    def manage_followers(self,value):
        self.followers += value
        if self.followers < 0 : 
            self.followers = 0

    def follow(self,user):
        self.following += 1
        user.followers +=1




user_1 = User(
    user_id="001",
    name="Shivam",
)
user_2 = User("Samrat", "002")

user_1.follow(user_2)
print('user_1 followers : ', user_1.followers)
print('user_1 following : ', user_1.following)
print('user_2 followers : ', user_2.followers)
print('user_2 following : ', user_2.following)
