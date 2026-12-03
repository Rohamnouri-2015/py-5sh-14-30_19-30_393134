



list_music={}
def delete(list_music:dict,category:str,singer:str,song:str)->dict:
    if category in list_music:
        if singer in list_music[category]:
            if song in list_music[category][singer]:
                list_music[category][singer].remove(song)
    return
