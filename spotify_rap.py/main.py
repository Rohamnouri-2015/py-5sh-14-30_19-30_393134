



from ast import Delete

from show import *
from add import *
from delete import *
while True:
    print ("spotify rap play list")
    
    playlist={"old":{"EMINEM":["mocking bread","the real slim shady","without me"],"xxxtentacion":["hope","sad","reveng","moonlighet","look at me"],"lil peep":["faling down","the way i see whink","star shopping","about u","gym class"],"juice wrld":["lucid dream","suicidal","burn","legend","fine china"]}},{"jadid":{"NF":["paid my dues","the search","let you down","hope","time","clouds"],"trippie red":["miss the range","1400/999 freestyle","never ever land","type best","weeeeee"],"lil tracy":["awful things","pain","witch blades","see u in hell","paranoid"],"lil pump":["welcome to the party","yummy!","arms around you","i love it"]}},{"king von":["crazy store","ride","no flawes","took her to the o"]}
    
    while True:
        menu_playlist=input("1.show playlist     2.add song     3.delete song   4.exit: ")
        match menu_playlist:
            case "1":
                show(playlist)
            case "2":
                add_category=input("what style ? :old,new  : ")
                add_singer=input("what's the singer :")
                add_song=input("name of music:")
                add(add_category,add_singer,add_song)
            case "3":
                delete_category=input("whats music : ")
                delete_singer=input(" what ?: ")
                delete_song=input("what ?: ")
                delete(playlist,delete_category,delete_singer,delete_song)
            case "4":
                print("good bye")
                break
            case   _:
                print("error")


                
        
                                

                        





                


        
        

        
        




