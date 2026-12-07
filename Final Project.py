import csv
import matplotlib.pyplot as plt
import numpy as np
#Functions:
def leagueAvg(statName):
    total=0
    for player in players:
        val=players[player][stats[statName][0]]
        if val=='':
            continue
        else:
            total+=float(val)
    return total/len(players)
        
def ranking(statName, numOfPlayers):
    ranks=[]
    for player in players:
        if players[player][stats[statName][0]] == '':
            statx = 0
        else:
            statx=float(players[player][stats[statName][0]])
        ranks.append([player, statx])
    ranks.sort(key=lambda x: x[1], reverse=True)
    numOfPlayers=int(numOfPlayers)
    ranks=ranks[:numOfPlayers]
    print("\n" + "="*40)
    print(f"TOP {numOfPlayers} PLAYERS BY {statName.upper()}")
    print("League Average:", round(leagueAvg(statName),4))
    print("="*40)

    print(f"{'Rank':<6}{'Player':<28}{'Stat':>8}")
    print("-"*40)
    count=1
    for r in ranks:
        print(f"{count:<6}{r[0]:<28}{r[1]:>8.2f}")
        count+=1
    print("="*40)

def rankingBar(statName, numOfPlayers):
    ranks=[]
    for player in players:
        if players[player][stats[statName][0]] == '':
            statx = 0
        else:
            statx = float(players[player][stats[statName][0]])
        ranks.append([player, statx])
    ranks.sort(key=lambda x: x[1], reverse=True)
    numOfPlayers=int(numOfPlayers)
    ranks=ranks[:numOfPlayers]
    names=[]
    values=[]
    for r in ranks:
        names.append(r[0])
        values.append(r[1])
    plt.bar(names, values)
    plt.xlabel("Players")
    plt.ylabel(statName)
    plt.title("Top " + str(numOfPlayers) + " Players by " + statName)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def scatter(xstat, ystat):
    xvals=[]
    yvals=[]
    for player in players:
        if players[player][stats[xstat][0]]=='':
            xvals.append(0)
        else:
            xvals.append(float(players[player][stats[xstat][0]]))
        if players[player][stats[ystat][0]]=='':
            yvals.append(0)
        else:
            yvals.append(float(players[player][stats[ystat][0]]))
    plt.scatter(xvals, yvals)
    plt.xlabel(xstat)
    plt.ylabel(ystat)
    plt.title(xstat.capitalize() + " vs " + ystat.capitalize())
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

def stackedBarChart(xstat, ystat):
    categories = []
    ycategories = []
    values = {}
    for player in players:
        xvalue = players[player][stats[xstat][0]]
        yvalue = players[player][stats[ystat][0]]
        if xvalue not in categories:
            categories.append(xvalue)
        if yvalue not in ycategories:
            ycategories.append(yvalue)
    for category in categories:
        values[category] = [0] * len(ycategories)
    for player in players:
        xvalue = players[player][stats[xstat][0]]
        yvalue = players[player][stats[ystat][0]]
        if xvalue=='' or yvalue =='':
            continue 
        xcode = categories.index(xvalue)
        ycode = ycategories.index(yvalue)
        values[xvalue][ycode] += 1
    fig, ax = plt.subplots()

    bottom = np.zeros(len(categories))

    for i in range(len(ycategories)):
        heights = []

        for category in categories:
            heights.append(values[category][i])

        ax.bar(categories, heights, bottom=bottom, label=ycategories[i])
        bottom += np.array(heights)

    ax.set_xlabel(xstat)
    ax.set_ylabel("Number of Players")
    ax.set_title("Players by " + xstat + " and " + ystat)
    ax.legend(title=ystat)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.show()

def barChart(xstat, ystat, at):
    categories=[]
    values={}
    results=[]
    for player in players:
        if players[player][stats[xstat][0]] not in categories:
            categories.append(players[player][stats[xstat][0]])
    for category in categories:
        values[category]=[]
    for player in players:
        category=players[player][stats[xstat][0]]
        value=players[player][stats[ystat][0]]
        if value !='':
            values[category].append(float(value))
    for category in categories:
        if len(values[category])==0:
            results.append(0)
        elif at=="a":
            results.append(sum(values[category])/len(values[category]))
        elif at=="t":
            results.append(sum(values[category]))
        else:
            print("Invalid chart type")
            

    fig, ax = plt.subplots()
    ax.bar(categories, results)
    ax.set_xlabel(xstat)
    if at=="a":
        ax.set_ylabel("Average "+ystat)
        ax.set_title("Average "+ystat +" by "+ xstat)
    elif at=="t":
        ax.set_ylabel("Total "+ystat)
        ax.set_title("Total "+ystat+" by "+xstat)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()



def autoAnalyze():

    if sport == "basketball":

        if pt == "p":
            print("\nBASKETBALL PLAYER ANALYSIS")

            ranks = ["ppg", "assists", "total rebounds", "steals"]
            for rank in ranks:
                ranking(rank, 10)

            barChart("position", "assists", "a")
            barChart("position", "ppg", "a")
            scatter("games started", "ppg")
            scatter("assists", "points")

        elif pt == "t":
            print("\nBASKETBALL TEAM ANALYSIS")

            ranks = ["ppg", "points", "total rebounds", "steals"]
            for rank in ranks:
                ranking(rank, 10)

            scatter("three point %", "ppg")
            scatter("field goal %", "ppg")
            scatter("total rebounds", "points")


    elif sport == "football":

        if pt == "p":

            if prer == "p":
                print("\nQUARTERBACK ANALYSIS")

                ranks = ["passing yards", "passing touchdowns",
                         "passer rating", "completion percentage"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "passing yards", "a")
                scatter("passing yards", "passing touchdowns")
                scatter("completions", "passing yards")

            elif prer == "re":
                print("\nRECEIVER ANALYSIS")
                ranks = ["receiving yards", "receiving touchdowns",
                         "receptions", "catch percentage"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "receiving yards", "a")
                scatter("targets", "receptions")
                scatter("receptions", "receiving yards")

            elif prer == "r":
                print("\nRUSHING ANALYSIS")
                ranks = ["rushing yards", "rushing touchdowns",
                         "yards per attempt"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "rushing yards", "a")
                scatter("rushing attempts", "rushing yards")
                scatter("rushing yards", "rushing touchdowns")

        elif pt == "t":
            print("\nFOOTBALL TEAM ANALYSIS")
            ranks = ["points", "total yards", "passing yards",
                     "rushing yards", "score percentage"]
            for rank in ranks:
                ranking(rank, 10)
            scatter("total yards", "points")
            scatter("passing yards", "points")
            scatter("rushing yards", "points")

    elif sport == "baseball":
        if pt == "p":
            if bpf == "b":
                print("\nBASEBALL HITTER ANALYSIS")
                ranks = ["wins above replacement", "home runs",
                         "runs batted in", "batting average",
                         "on base plus slugging"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "home runs", "a")
                barChart("team", "batting average", "a")
                scatter("home runs", "runs batted in")
                scatter("batting average", "on base plus slugging")
            elif bpf == "p":
                print("\nBASEBALL PITCHER ANALYSIS")
                ranks = ["wins above replacement", "wins",
                         "strikeouts", "earned run average",
                         "strikeout to walk ratio"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "strikeouts", "a")
                barChart("team", "earned run average", "a")
                scatter("strikeouts", "earned run average")
                scatter("wins", "strikeouts")
            elif bpf == "f":
                print("\nBASEBALL PLAYER FIELDING ANALYSIS")
                ranks = ["defensive runs saved", "total zone runs",
                         "fielding percentage"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "fielding percentage", "a")
                scatter("total chances", "errors")
                scatter("putouts", "assists")
        elif pt == "t":
            if bpf == "b":
                print("\nBASEBALL TEAM BATTING ANALYSIS")
                ranks = ["runs", "home runs", "batting average",
                         "on base plus slugging"]
                for rank in ranks:
                    ranking(rank, 10)
                scatter("home runs", "runs")
                scatter("hits", "runs")
                scatter("batting average", "on base plus slugging")
            elif bpf == "p":
                print("\nBASEBALL TEAM PITCHING ANALYSIS")
                ranks = ["wins", "win percentage", "strikeouts",
                         "earned run average"]
                for rank in ranks:
                    ranking(rank, 10)
                scatter("strikeouts", "earned run average")
                scatter("wins", "runs allowed")
            elif bpf == "f":
                print("\nBASEBALL TEAM FIELDING ANALYSIS")
                ranks = ["fielding percentage", "defensive efficiency",
                         "total zone runs", "defensive runs saved"]
                for rank in ranks:
                    ranking(rank, 10)
                scatter("total chances", "errors")
                scatter("putouts", "assists")


    elif sport == "hockey":

        if pt == "p":
            if sg == "s":
                print("\nHOCKEY SKATER ANALYSIS")
                ranks = ["points", "goals", "assists",
                         "plus minus", "shooting percentage"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "points", "a")
                scatter("goals", "assists")
                scatter("shots on goal", "goals")

            elif sg == "g":
                print("\nHOCKEY GOALIE ANALYSIS")

                ranks = ["wins", "save percentage",
                         "goals saved above average", "quality starts"]
                for rank in ranks:
                    ranking(rank, 10)
                barChart("team", "save percentage", "a")
                scatter("shots against", "saves")
                scatter("goals against", "save percentage")

        elif pt == "t":
            print("\nHOCKEY TEAM ANALYSIS")
            ranks = ["points", "wins", "goals for",
                     "power play percentage", "penalty kill percentage"]
            for rank in ranks:
                ranking(rank, 10)
            scatter("goals for", "goals against")
            scatter("shots", "goals for")
            scatter("power play percentage", "points")


    elif sport == "soccer":
        print("\nSOCCER TEAM ANALYSIS")
        ranks = ["goals", "assists", "goals + assists",
                 "goals per 90", "possession"]
        for rank in ranks:
            ranking(rank, 10)
        barChart("squad", "goals", "a")
        barChart("squad", "assists", "a")
        scatter("possession", "goals")
        scatter("goals", "assists")

   
while True:
    dataset=input("Name of CSV file:")
    while True:
        if dataset.endswith(".csv")==False:
            dataset=dataset+".csv"
        try:
            file=open(dataset)
            break
        except FileNotFoundError:
            print("Invalid dataset, Make sure file is .csv")
            dataset = input("Enter the name of the dataset: ")
    while True:
        sport=input("Sport being analyzed:").lower()
        validSports=["basketball", "football", "baseball","hockey","soccer"]
        if sport in validSports:
            break
        else:
            print("Invalid sport, valid sports are basketball, football, baseball, hockey, and soccer")
            
    file= open(dataset)
    players={}
    lines=file.readlines()
    for line in lines[1:2]:
        parts=line.split(",")
        if parts[0].isdigit():
            for line in lines[1:]:
                parts=line.split(",")
                players[parts[1]]=parts[2:]
        else:
            for line in lines[1:]:
                parts=line.split(",")
                players[parts[0]]=parts[1:]


    if sport=="basketball":
        while True:
            pt=input("Player or team stats(p/t)?")
            accepted=["p","t"]
            if isinstance(pt, str)==False:
                print("Please input either p or t")
            elif pt in accepted:
                break
            else:
                print("Please input either p or t")

        if pt=="t":
            stats = {
        "games": [0, "n"],
        "minutes played": [1, "n"],
        "field goals": [2, "n"],
        "field goals attempted": [3, "n"],
        "field goal %": [4, "n"],
        "3 pointers": [5, "n"],
        "3 pointers attempted": [6, "n"],
        "3 point %": [7, "n"],
        "2 pointers": [8, "n"],
        "2 pointers attempted": [9, "n"],
        "2 point %": [10, "n"],
        "free throws": [11, "n"],
        "free throws attempted": [12, "n"],
        "free throw %": [13, "n"],
        "offensive rebounds": [14, "n"],
        "defensive rebounds": [15, "n"],
        "total rebounds": [16, "n"],
        "assists": [17, "n"],
        "steals": [18, "n"],
        "blocks": [19, "n"],
        "turnovers": [20, "n"],
        "personal fouls": [21, "n"],
        "points": [22, "n"],
        "ppg": [23, "n"]
    }
        
        if pt=="p":
            stats = {
                 "age": [0, "n"],
                "team": [1, "c"],
                "position": [2, "c"],
                "games played": [3, "n"],
                "games started": [4, "n"],
                "minutes played": [5, "n"],
                "field goals": [6, "n"],
                "field goals attempted": [7, "n"],
                "field goal %": [8, "n"],
                "3 pointers": [9, "n"],
                "3 pointers attempted": [10, "n"],
                "3 point %": [11, "n"],
                "2 pointers": [12, "n"],
                "2 pointers attempted": [13, "n"],
                "2 point %": [14, "n"],
                "effective field goal %": [15, "n"],
                "free throws": [16, "n"],
                "free throws attempted": [17, "n"],
                "free throw %": [18, "n"],
                "o rebounds": [19, "n"],
                "d rebounds": [20, "n"],
                "total rebounds": [21, "n"],
                "assists": [22, "n"],
                "steals": [23, "n"],
                "blocks": [24, "n"],
                "turnovers": [25, "n"],
                "personal fouls": [26, "n"],
                "points": [27, "n"],
                "triple-doubles": [28, "n"],
                "player-additional": [29, "c"],
                "ppg": [30, "n"]
        }
    elif sport=="soccer":
        stats = {
        "squad": [0, "c"],
        "players": [1, "n"],
        "age": [2, "n"],
        "possession": [3, "n"],
        "matches played": [4, "n"],
        "starts": [5, "n"],
        "minutes": [6, "n"],
        "90s played": [7, "n"],
        "goals": [8, "n"],
        "assists": [9, "n"],
        "goals + assists": [10, "n"],
        "goals minus penalties": [11, "n"],
        "penalties scored": [12, "n"],
        "penalties attempted": [13, "n"],
        "yellow cards": [14, "n"],
        "red cards": [15, "n"],
        "goals per 90": [16, "n"],
        "assists per 90": [17, "n"],
        "goals + assists per 90": [18, "n"],
        "non-penalty goals per 90": [19, "n"],
        "goals + assists minus penalties per 90": [20, "n"]
    }
    elif sport=="football":
        while True:
            pt=input("Player or team stats(p/t)?")
            accepted=["p","t"]
            if isinstance(pt, str)==False:
                print("Please input either p or t")
            elif pt in accepted:
                break
            else:
                print("Please input either p or t")
        if pt=="t":
            stats = {
                "games": [0, "n"],
                "points": [1, "n"],
                "total yards": [2, "n"],
                "plays": [3, "n"],
                "yards per play": [4, "n"],
                "turnovers": [5, "n"],
                "fumbles lost": [6, "n"],
                "first downs": [7, "n"],
                "completions": [8, "n"],
                "passing attempts": [9, "n"],
                "passing yards": [10, "n"],
                "passing touchdowns": [11, "n"],
                "interceptions": [12, "n"],
                "net yards per pass attempt": [13, "n"],
                "passing first downs": [14, "n"],
                "rushing attempts": [15, "n"],
                "rushing yards": [16, "n"],
                "rushing touchdowns": [17, "n"],
                "yards per rush": [18, "n"],
                "rushing first downs": [19, "n"],
                "penalties": [20, "n"],
                "penalty yards": [21, "n"],
                "penalty first downs": [22, "n"],
                "score percentage": [23, "n"],
                "turnover percentage": [24, "n"],
                "expected points added": [25, "n"]
            }
        elif pt=="p":
            while True:
                prer=input("Passing, receiving, or rushing(p/re/r)?")
                accepte=["p","re", "r"]
                if prer in accepte:
                    break
                else:
                    print("Please input either p, re, or r")
            if prer=="p":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "position": [2, "c"],
        "games": [3, "n"],
        "games started": [4, "n"],
        "quarterback record": [5, "c"],
        "completions": [6, "n"],
        "passing attempts": [7, "n"],
        "completion percentage": [8, "n"],
        "passing yards": [9, "n"],
        "passing touchdowns": [10, "n"],
        "touchdown percentage": [11, "n"],
        "interceptions": [12, "n"],
        "interception percentage": [13, "n"],
        "first downs": [14, "n"],
        "success percentage": [15, "n"],
        "longest pass": [16, "n"],
        "yards per attempt": [17, "n"],
        "adjusted yards per attempt": [18, "n"],
        "yards per completion": [19, "n"],
        "passing yards per game": [20, "n"],
        "passer rating": [21, "n"],
        "quarterback rating": [22, "n"],
        "sacks": [23, "n"],
        "sack yards": [24, "n"],
        "sack percentage": [25, "n"],
        "net yards per attempt": [26, "n"],
        "adjusted net yards per attempt": [27, "n"],
        "fourth quarter comebacks": [28, "n"],
        "game winning drives": [29, "n"],
        "awards": [30, "c"],
        "player additional": [31, "c"]
    }
            elif prer=="re":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "position": [2, "c"],
        "games played": [3, "n"],
        "games started": [4, "n"],
        "targets": [5, "n"],
        "receptions": [6, "n"],
        "receiving yards": [7, "n"],
        "yards per reception": [8, "n"],
        "receiving touchdowns": [9, "n"],
        "receiving first downs": [10, "n"],
        "success percentage": [11, "n"],
        "longest reception": [12, "n"],
        "receptions per game": [13, "n"],
        "receiving yards per game": [14, "n"],
        "catch percentage": [15, "n"],
        "yards per target": [16, "n"],
        "fumbles": [17, "n"],
        "awards": [18, "c"],
        "player additional": [19, "c"]
    }
            elif prer=="r":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "position": [2, "c"],
        "games": [3, "n"],
        "games started": [4, "n"],
        "rushing attempts": [5, "n"],
        "rushing yards": [6, "n"],
        "rushing touchdowns": [7, "n"],
        "rushing first downs": [8, "n"],
        "success percentage": [9, "n"],
        "longest rush": [10, "n"],
        "yards per attempt": [11, "n"],
        "rushing yards per game": [12, "n"],
        "attempts per game": [13, "n"],
        "fumbles": [14, "n"],
        "awards": [15, "c"],
        "player additional": [16, "c"]
    }
    elif sport=="baseball":
        while True:
            pt=input("Player or team stats(p/t)?")
            accepted=["p","t"]
            if isinstance(pt, str)==False:
                print("Please input either p or t")
            elif pt in accepted:
                break
            else:
                print("Please input either p or t")
        while True:
            bpf=input("Batting, pitching, or feilding(b/p/f)?")
            accept=["p","b","f"]
            if bpf in accept:
                break
            else:
                print("Please input either b, p, or f")
        if pt=="t":
            if bpf=="b":
                stats = {
        "batters": [0, "n"],
        "batting age": [1, "n"],
        "runs per game": [2, "n"],
        "games": [3, "n"],
        "plate appearances": [4, "n"],
        "at bats": [5, "n"],
        "runs": [6, "n"],
        "hits": [7, "n"],
        "doubles": [8, "n"],
        "triples": [9, "n"],
        "home runs": [10, "n"],
        "runs batted in": [11, "n"],
        "stolen bases": [12, "n"],
        "caught stealing": [13, "n"],
        "walks": [14, "n"],
        "strikeouts": [15, "n"],
        "batting average": [16, "n"],
        "on base percentage": [17, "n"],
        "slugging percentage": [18, "n"],
        "on base plus slugging": [19, "n"],
        "ops plus": [20, "n"],
        "total bases": [21, "n"],
        "grounded into double plays": [22, "n"],
        "hit by pitch": [23, "n"],
        "sacrifice hits": [24, "n"],
        "sacrifice flies": [25, "n"],
        "intentional walks": [26, "n"],
        "left on base": [27, "n"]
    }
            elif bpf=="p":
                stats = {
        "pitchers": [0, "n"],
        "pitching age": [1, "n"],
        "runs allowed per game": [2, "n"],
        "wins": [3, "n"],
        "losses": [4, "n"],
        "win percentage": [5, "n"],
        "earned run average": [6, "n"],
        "games": [7, "n"],
        "games started": [8, "n"],
        "games finished": [9, "n"],
        "complete games": [10, "n"],
        "team shutouts": [11, "n"],
        "combined shutouts": [12, "n"],
        "saves": [13, "n"],
        "innings pitched": [14, "n"],
        "hits allowed": [15, "n"],
        "runs allowed": [16, "n"],
        "earned runs": [17, "n"],
        "home runs allowed": [18, "n"],
        "walks allowed": [19, "n"],
        "intentional walks allowed": [20, "n"],
        "strikeouts": [21, "n"],
        "hit batters": [22, "n"],
        "balks": [23, "n"],
        "wild pitches": [24, "n"],
        "batters faced": [25, "n"],
        "era plus": [26, "n"],
        "fielding independent pitching": [27, "n"],
        "walks hits per inning pitched": [28, "n"],
        "hits per 9 innings": [29, "n"],
        "home runs per 9 innings": [30, "n"],
        "walks per 9 innings": [31, "n"],
        "strikeouts per 9 innings": [32, "n"],
        "strikeout to walk ratio": [33, "n"],
        "left on base": [34, "n"]
    }
            elif bpf=="f":
                stats = {
        "fielders": [0, "n"],
        "runs allowed per game": [1, "n"],
        "defensive efficiency": [2, "n"],
        "games": [3, "n"],
        "games started": [4, "n"],
        "complete games": [5, "n"],
        "innings": [6, "n"],
        "total chances": [7, "n"],
        "putouts": [8, "n"],
        "assists": [9, "n"],
        "errors": [10, "n"],
        "double plays": [11, "n"],
        "fielding percentage": [12, "n"],
        "total zone runs": [13, "n"],
        "total zone runs per year": [14, "n"],
        "defensive runs saved": [15, "n"],
        "defensive runs saved per year": [16, "n"],
        "range runs": [17, "n"]
    }
        if pt=="p":
            if bpf=="b":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "league": [2, "c"],
        "wins above replacement": [3, "n"],
        "games": [4, "n"],
        "plate appearances": [5, "n"],
        "at bats": [6, "n"],
        "runs": [7, "n"],
        "hits": [8, "n"],
        "doubles": [9, "n"],
        "triples": [10, "n"],
        "home runs": [11, "n"],
        "runs batted in": [12, "n"],
        "stolen bases": [13, "n"],
        "caught stealing": [14, "n"],
        "walks": [15, "n"],
        "strikeouts": [16, "n"],
        "batting average": [17, "n"],
        "on base percentage": [18, "n"],
        "slugging percentage": [19, "n"],
        "on base plus slugging": [20, "n"],
        "ops plus": [21, "n"],
        "weighted on base average": [22, "n"],
        "batting runs plus": [23, "n"],
        "total bases": [24, "n"],
        "grounded into double plays": [25, "n"],
        "hit by pitch": [26, "n"],
        "sacrifice hits": [27, "n"],
        "sacrifice flies": [28, "n"],
        "intentional walks": [29, "n"],
        "position": [30, "c"],
        "awards": [31, "c"],
        "player additional": [32, "c"]
    }
            elif bpf=="p":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "league": [2, "c"],
        "wins above replacement": [3, "n"],
        "wins": [4, "n"],
        "losses": [5, "n"],
        "win percentage": [6, "n"],
        "earned run average": [7, "n"],
        "games": [8, "n"],
        "games started": [9, "n"],
        "games finished": [10, "n"],
        "complete games": [11, "n"],
        "shutouts": [12, "n"],
        "saves": [13, "n"],
        "innings pitched": [14, "n"],
        "hits allowed": [15, "n"],
        "runs allowed": [16, "n"],
        "earned runs": [17, "n"],
        "home runs allowed": [18, "n"],
        "walks allowed": [19, "n"],
        "intentional walks": [20, "n"],
        "strikeouts": [21, "n"],
        "hit batters": [22, "n"],
        "balks": [23, "n"],
        "wild pitches": [24, "n"],
        "batters faced": [25, "n"],
        "era plus": [26, "n"],
        "fielding independent pitching": [27, "n"],
        "walks hits per inning pitched": [28, "n"],
        "hits per 9 innings": [29, "n"],
        "home runs per 9 innings": [30, "n"],
        "walks per 9 innings": [31, "n"],
        "strikeouts per 9 innings": [32, "n"],
        "strikeout to walk ratio": [33, "n"],
        "awards": [34, "c"],
        "player additional": [35, "c"]
    }
            elif bpf=="f":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "league": [2, "c"],
        "games": [3, "n"],
        "games started": [4, "n"],
        "complete games": [5, "n"],
        "innings": [6, "n"],
        "total chances": [7, "n"],
        "putouts": [8, "n"],
        "assists": [9, "n"],
        "errors": [10, "n"],
        "double plays": [11, "n"],
        "fielding percentage": [12, "n"],
        "total zone runs": [13, "n"],
        "total zone runs per year": [14, "n"],
        "defensive runs saved": [15, "n"],
        "defensive runs saved per year": [16, "n"],
        "range factor per 9 innings": [17, "n"],
        "league range factor per 9 innings": [18, "n"],
        "range factor per game": [19, "n"],
        "league range factor per game": [20, "n"],
        "passed balls": [21, "n"],
        "wild pitches": [22, "n"],
        "stolen bases": [23, "n"],
        "caught stealing": [24, "n"],
        "caught stealing percentage": [25, "n"],
        "pickoffs": [26, "n"],
        "position": [27, "c"],
        "awards": [28, "c"],
        "player additional": [29, "c"]
    }
    elif sport=="hockey":
        while True:
            pt=input("Player or team stats(p/t)?")
            accepted=["p","t"]
            if isinstance(pt, str)==False:
                print("Please input either p or t")
            elif pt in accepted:
                break
            else:
                print("Please input either p or t")
        if pt=="t":
            stats = {
        "average age": [0, "n"],
        "games played": [1, "n"],
        "wins": [2, "n"],
        "losses": [3, "n"],
        "overtime losses": [4, "n"],
        "points": [5, "n"],
        "points percentage": [6, "n"],
        "goals for": [7, "n"],
        "goals against": [8, "n"],
        "shootout wins": [9, "n"],
        "shootout losses": [10, "n"],
        "simple rating system": [11, "n"],
        "strength of schedule": [12, "n"],
        "goals for per game": [13, "n"],
        "goals against per game": [14, "n"],
        "power play goals": [15, "n"],
        "power play opportunities": [16, "n"],
        "power play percentage": [17, "n"],
        "power play goals against": [18, "n"],
        "penalty kill opportunities against": [19, "n"],
        "penalty kill percentage": [20, "n"],
        "shorthanded goals": [21, "n"],
        "shorthanded goals against": [22, "n"],
        "penalty minutes per game": [23, "n"],
        "opponent penalty minutes per game": [24, "n"],
        "shots": [25, "n"],
        "shooting percentage": [26, "n"],
        "shots against": [27, "n"],
        "save percentage": [28, "n"],
        "shutouts": [29, "n"]
    }
        if pt=="p":
            while True:
                sg=input("Skaters or goalies(s/g)?")
                accep=["s","g"]
                if sg in accep:
                    break
                else:
                    print("Please input either s or g")
            if sg=="s":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "position": [2, "c"],
        "games played": [3, "n"],
        "goals": [4, "n"],
        "assists": [5, "n"],
        "points": [6, "n"],
        "plus minus": [7, "n"],
        "penalty minutes": [8, "n"],
        "even strength goals": [9, "n"],
        "power play goals": [10, "n"],
        "shorthanded goals": [11, "n"],
        "game winning goals": [12, "n"],
        "even strength assists": [13, "n"],
        "power play assists": [14, "n"],
        "shorthanded assists": [15, "n"],
        "shots on goal": [16, "n"],
        "shooting percentage": [17, "n"],
        "total shots attempted": [18, "n"],
        "time on ice": [19, "c"],
        "average time on ice": [20, "c"],
        "faceoff wins": [21, "n"],
        "faceoff losses": [22, "n"],
        "faceoff percentage": [23, "n"],
        "blocked shots": [24, "n"],
        "hits": [25, "n"],
        "takeaways": [26, "n"],
        "giveaways": [27, "n"],
        "awards": [28, "c"],
        "player additional": [29, "c"]
    }
            elif sg=="g":
                stats = {
        "age": [0, "n"],
        "team": [1, "c"],
        "position": [2, "c"],
        "games played": [3, "n"],
        "games started": [4, "n"],
        "wins": [5, "n"],
        "losses": [6, "n"],
        "overtime losses": [7, "n"],
        "goals against": [8, "n"],
        "shots against": [9, "n"],
        "saves": [10, "n"],
        "save percentage": [11, "n"],
        "goals against average": [12, "n"],
        "shutouts": [13, "n"],
        "minutes played": [14, "c"],
        "quality starts": [15, "n"],
        "quality start percentage": [16, "n"],
        "really bad starts": [17, "n"],
        "goals against percentage": [18, "n"],
        "goals saved above average": [19, "n"],
        "goals against average adjusted": [20, "n"],
        "goals saved per start": [21, "n"],
        "goals": [22, "n"],
        "assists": [23, "n"],
        "points": [24, "n"],
        "penalty minutes": [25, "n"],
        "awards": [26, "c"],
        "player additional": [27, "c"]
    }

    #Adding PPG(idk why sports reference doesnt have this lol)
    if sport=="basketball":
        if pt=="p":
            for player in players:
                points=float(players[player][27])
                games=float(players[player][3])
                if games==0:
                    ppg=0
                else:
                    ppg=points/games
                players[player].append(ppg)
        if pt=="t":
            for player in players:
                points=float(players[player][24])
                games=float(players[player][1])
                if games==0:
                    ppg=0
                else:
                    ppg=points/games
                players[player].append(ppg)

     

    while True:
        autoInput=input("Would you like to anaylize the data yourself, or auto analyze the dataset(auto/self)?").lower()
        accepted=["auto", "self"]
        if autoInput in accepted:
            break
        else:
            print("Please input either auto or self")
    if autoInput=="auto":
        autoAnalyze()
    times=0   
    while True:
        
        if times==0:
            while True:
                yesorno=input("Would you like to veiew a ranking or make a graph(y/n)?").lower()
                a=["y","n"]
                if yesorno in a:
                    break
                else:
                    print("Please input y or n")
            if yesorno=="n":
                break
            
        fun=input("Veiew a ranking or make a graph(rank/graph)?").lower()


        if fun=="rank":
            while True:
                statName=input("What statistic do you want Ranked?").lower()
                if statName in stats:
                    break
                else:
                    print("invalid input")
            while True:
                num=(input("How many players would you like to see?"))
                if num.isdigit==False:
                    print("Please input a valid whole number")
                else:
                    break
            while True:
                t=input("Graph or list?").lower()
                acc=["graph", "list"]
                if t in acc:
                    break
                else:
                    print("Please either input `graph` or `list`")

            if t=="graph":
                rankingBar(statName, num)
            else:
                print(ranking(statName, num))

        if fun=="graph":
            while True:
                v1=input("First variable(x):")
                if v1 in stats:
                    break
                else:
                    print("invalid input")
            while True:
                v2=input("Second variable(y)")
                if v2 in stats:
                    break
                else:
                    print("invalid input")
            if stats[v1][1]=="n" and stats[v2][1]=="n":
                scatter(v1, v2)
            elif stats[v1][1]=="c" and stats[v2][1]=="c":
                stackedBarChart(v1, v2)
            elif stats[v1][1]=="c" and stats[v2][1]=="n":
                while True:
                    t=input("Do you want totals, or averages(t/a)?").lower()
                    acc=["t","a"]
                    if t in acc:
                        break
                    else:
                        print("Please input t or a")
                        
                barChart(v1,v2,t)
        while True:
            yn=input("Would you like to make another graph/ranking(y/n)?")
            ac=["y","n"]
            if yn in ac:
                break
            else:
                print("Please either answer with y or n")
        if yn=="y":
            times+=1 
            continue
        if yn=="n":
            while True:
                continu=input("Would you like to keep analyzing this dataset, analyze a new dataset, or quit(same, new, quit)?")
                a=["same", "new", "quit"]
                if continu in a:
                    break
                else:
                    print("Please input same, new, or quit")
            if continu=="new" or continu=="quit":
                break
        if continu=="quit":
            break
    if continu=="quit":
        break
print("Goodbye!")
    
        
        
        
        



        
        


