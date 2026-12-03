



list_music={}
def add(list_music:dict,category:str,singer:str,song:str)->dict:
    """_summary_

    Args:
        category (str): style
        song (str): song

    Returns:
        list of music
    """
    if category not in list_music:
        list_music[category]=[]
    if singer not in list_music[category]:list_music[category][singer]=[]
    
    else:
        res=list_music[category][singer].append(song)
        print(res)
        return