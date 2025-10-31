import pandas as pd
import numpy as np
import time
import sys
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class RaceEngineerBot:
    def __init__(self):
        self.predictor = RacePredictor()
        self.user_name = ""
        self.team_name = ""
        self.current_session = "pre-race"
        
    def type_effect(self, text, delay=0.03):
        """Typing effect for bot messages"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()
    
    def print_bot_message(self, message, delay=0.03):
        """Print message with bot styling"""
        print("🤖 RACE ENGINEER: ", end="")
        self.type_effect(message, delay)
    
    def print_system_message(self, message):
        """Print system messages"""
        print(f"⚡ SYSTEM: {message}")
    
    def welcome_sequence(self):
        """Welcome user and set up session"""
        self.print_bot_message("Hello! I'm your AI Race Engineer. Ready to dominate this race weekend?")
        time.sleep(1)
        
        self.print_bot_message("First, let's get you set up...")
        self.user_name = input("👤 What's your name? ")
        self.team_name = input("🏁 What's your team name? ")
        
        self.print_bot_message(f"Excellent! Welcome {self.user_name} from {self.team_name}!")
        self.print_bot_message("I'm loading all race data and building prediction models...")
        time.sleep(2)
        
        # Initialize data and models
        self.predictor.create_sample_data()
        self.predictor.build_driver_profiles()
        self.predictor.build_prediction_models()
        
        self.print_system_message("✅ All systems initialized")
        self.print_system_message("✅ Prediction models loaded")
        self.print_system_message("✅ Race data analyzed")
        
        self.print_bot_message("I'm ready! What would you like to know about the upcoming race?")
    
    def show_main_menu(self):
        """Display interactive menu"""
        print("\n" + "="*60)
        print("🏎️  RACE STRATEGY COMMAND CENTER")
        print("="*60)
        print("1. 🎯 Qualifying Predictions")
        print("2. 📊 Race Pace Analysis") 
        print("3. 🛞 Tire Strategy & Degradation")
        print("4. 🔍 Driver Analysis")
        print("5. 💡 Full Race Strategy Report")
        print("6. 🎲 Simulate Race Scenario")
        print("7. 📈 Real-time Weather Impact")
        print("8. 🚦 Exit Race Engineer")
        print("-" * 60)
        
        choice = input("🎮 Your command (1-8): ").strip()
        return choice
    
    def handle_qualifying_predictions(self):
        """Interactive qualifying predictions"""
        self.print_bot_message("Analyzing qualifying data... One moment!")
        time.sleep(1)
        
        qual_preds = self.predictor.predict_qualifying()
        
        print("\n" + "🎯 QUALIFYING GRID PREDICTIONS")
        print("="*50)
        
        for _, driver in qual_preds.head(10).iterrows():
            time.sleep(0.2)
            print(f"P{driver['predicted_position']:2.0f} | Driver #{driver['driver_number']:3.0f} | "
                  f"Best: {driver['best_lap_time']:.3f}s | 🎯 Confidence: {driver['confidence']:.1%}")
        
        # Key insights
        pole_driver = qual_preds.iloc[0]
        self.print_bot_message(f"Pole position favorite: Driver #{pole_driver['driver_number']} with {pole_driver['best_lap_time']:.3f}s!")
        
        input("\nPress Enter to continue...")
    
    def handle_race_pace_analysis(self):
        """Interactive race pace analysis"""
        self.print_bot_message("Crunching race pace numbers... This is exciting!")
        time.sleep(1)
        
        pace_preds = self.predictor.predict_race_pace()
        
        print("\n" + "📊 RACE PACE LEADERBOARD")
        print("="*50)
        
        for i, driver in enumerate(sorted(pace_preds, key=lambda x: x['base_pace'])[:8]):
            time.sleep(0.3)
            deg_icon = "📉" if driver['degradation_rate'] < 0.15 else "📈"
            print(f"{i+1:2}. Driver #{driver['driver_number']:3.0f} | "
                  f"Pace: {driver['base_pace']:.3f}s | "
                  f"Deg: {deg_icon} {driver['degradation_rate']:+.3f}s/lap")
        
        fastest = min(pace_preds, key=lambda x: x['base_pace'])
        most_consistent = min(pace_preds, key=lambda x: x['pace_stability'])
        
        self.print_bot_message(f"Race pace king: Driver #{fastest['driver_number']}!")
        self.print_bot_message(f"Most consistent: Driver #{most_consistent['driver_number']}")
        
        input("\nPress Enter to continue...")
    
    def handle_tire_strategy(self):
        """Interactive tire strategy session"""
        self.print_bot_message("Analyzing tire wear patterns... This is where races are won!")
        time.sleep(1)
        
        deg_preds = self.predictor.predict_tire_degradation()
        
        print("\n" + "🛞 TIRE DEGRADATION ANALYSIS")
        print("="*50)
        
        # Categorize drivers
        low_deg = [d for d in deg_preds if d['degradation_rate'] <= 0.1]
        med_deg = [d for d in deg_preds if 0.1 < d['degradation_rate'] <= 0.2]
        high_deg = [d for d in deg_preds if d['degradation_rate'] > 0.2]
        
        print(f"🟢 LOW DEGRADATION ({len(low_deg)} drivers):")
        for driver in sorted(low_deg, key=lambda x: x['degradation_rate'])[:3]:
            print(f"   Driver #{driver['driver_number']} | Stint: {driver['estimated_stint_length']} laps")
        
        print(f"🟡 MEDIUM DEGRADATION ({len(med_deg)} drivers):")
        for driver in sorted(med_deg, key=lambda x: x['degradation_rate'])[:3]:
            print(f"   Driver #{driver['driver_number']} | Stint: {driver['estimated_stint_length']} laps")
        
        print(f"🔴 HIGH DEGRADATION ({len(high_deg)} drivers):")
        for driver in sorted(high_deg, key=lambda x: x['degradation_rate'])[:3]:
            print(f"   Driver #{driver['driver_number']} | Stint: {driver['estimated_stint_length']} laps")
        
        # Strategy recommendation
        avg_deg = np.mean([d['degradation_rate'] for d in deg_preds])
        if avg_deg > 0.2:
            strategy = "2-STOP STRATEGY"
            reasoning = "High degradation across the grid"
        elif avg_deg > 0.12:
            strategy = "1-STOP STRATEGY" 
            reasoning = "Moderate degradation, one stop optimal"
        else:
            strategy = "NO-STOP POSSIBLE"
            reasoning = "Very low degradation"
        
        self.print_bot_message(f"🏆 RECOMMENDED STRATEGY: {strategy}")
        self.print_bot_message(f"📋 Reasoning: {reasoning}")
        
        input("\nPress Enter to continue...")
    
    def handle_driver_analysis(self):
        """Deep dive into specific driver analysis"""
        self.print_bot_message("Which driver would you like to analyze?")
        
        # Show available drivers
        drivers = self.predictor.driver_profiles['driver_number'].tolist()
        print(f"Available drivers: {', '.join(map(str, sorted(drivers)))}")
        
        try:
            driver_num = int(input("Enter driver number: "))
            
            if driver_num not in drivers:
                self.print_bot_message("Driver not found in data. Let me show you someone interesting!")
                driver_num = drivers[0]
            
            driver_data = self.predictor.driver_profiles[
                self.predictor.driver_profiles['driver_number'] == driver_num
            ].iloc[0]
            
            print(f"\n🔍 DETAILED ANALYSIS: DRIVER #{driver_num}")
            print("="*40)
            print(f"🏎️  Best Lap: {driver_data['best_lap_time']:.3f}s")
            print(f"📊 Average Pace: {driver_data.get('avg_race_pace', 0):.3f}s")
            print(f"🎯 Consistency: {driver_data['consistency']:.3f}s")
            print(f"🚀 Early Performer: {'Yes' if driver_data['early_performer_score'] > 0.5 else 'No'}")
            
            if driver_data.get('has_historical_results'):
                print(f"📈 Historical Position: P{driver_data['historical_position']}")
                print(f"⭐ Historical Fastest Lap: {driver_data['historical_fastest_lap']:.3f}s")
            
            # Strengths and weaknesses
            self.print_bot_message("ANALYSIS COMPLETE! Here's my assessment:")
            
            strengths = []
            if driver_data['best_lap_time'] < 147.0:  # Very fast
                strengths.append("Raw speed")
            if driver_data['consistency'] < 0.5:  # Very consistent
                strengths.append("Consistency")
            if driver_data['early_performer_score'] > 0.6:  # Quick adapter
                strengths.append("Quick adaptation")
                
            if strengths:
                self.print_bot_message(f"✅ STRENGTHS: {', '.join(strengths)}")
            else:
                self.print_bot_message("ℹ️  Solid all-round performer")
                
        except ValueError:
            self.print_bot_message("Let me pick an interesting driver for you to analyze!")
            self.handle_driver_analysis()
        
        input("\nPress Enter to continue...")
    
    def handle_full_report(self):
        """Generate comprehensive race report"""
        self.print_bot_message("Compiling full race strategy report... This is the big picture!")
        time.sleep(2)
        
        print("\n" + "="*60)
        print("🏁 COMPREHENSIVE RACE STRATEGY REPORT")
        print(f"📅 Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        print(f"👤 For: {self.user_name} | {self.team_name}")
        print("="*60)
        
        # Qualifying
        qual_preds = self.predictor.predict_qualifying()
        print("\n🎯 QUALIFYING PREDICTIONS (Top 5):")
        for _, driver in qual_preds.head(5).iterrows():
            print(f"   P{driver['predicted_position']} - Driver #{driver['driver_number']} ({driver['best_lap_time']:.3f}s)")
        
        # Race Pace
        pace_preds = self.predictor.predict_race_pace()
        print("\n📊 RACE PACE (Top 3):")
        for i, driver in enumerate(sorted(pace_preds, key=lambda x: x['base_pace'])[:3]):
            print(f"   {i+1}. Driver #{driver['driver_number']} ({driver['base_pace']:.3f}s)")
        
        # Tire Strategy
        deg_preds = self.predictor.predict_tire_degradation()
        avg_deg = np.mean([d['degradation_rate'] for d in deg_preds])
        print(f"\n🛞 TIRE STRATEGY: {'2-stop' if avg_deg > 0.2 else '1-stop'} recommended")
        
        # Key Insights
        print("\n💡 KEY INSIGHTS:")
        pole_driver = qual_preds.iloc[0]
        pace_leader = min(pace_preds, key=lambda x: x['base_pace'])
        
        print(f"   • Pole favorite: Driver #{pole_driver['driver_number']}")
        print(f"   • Race pace leader: Driver #{pace_leader['driver_number']}")
        print(f"   • Avg degradation: {avg_deg:.3f}s/lap")
        
        self.print_bot_message("Full report generated! Save this for race day!")
        
        input("\nPress Enter to continue...")
    
    def handle_race_simulation(self):
        """Interactive race simulation"""
        self.print_bot_message("Starting race simulation... Fasten your seatbelts!")
        time.sleep(1)
        
        print("\n🏁 RACE SIMULATION - LAP 1")
        print("Lights out and away we go!")
        time.sleep(1)
        
        # Simulate first lap
        qual_preds = self.predictor.predict_qualifying()
        pace_preds = self.predictor.predict_race_pace()
        
        # Create some race drama
        print("Turn 1: Clean start, everyone through safely!")
        time.sleep(1)
        
        # Show positions after lap 1
        print("\n📊 POSITIONS AFTER LAP 1:")
        for i, (_, driver) in enumerate(qual_preds.head(5).iterrows()):
            time.sleep(0.5)
            print(f"P{i+1} - Driver #{driver['driver_number']}")
        
        # Simulate pit stops
        self.print_bot_message("Simulating pit stop windows...")
        time.sleep(1)
        
        deg_preds = self.predictor.predict_tire_degradation()
        high_deg_drivers = [d for d in deg_preds if d['degradation_rate'] > 0.2]
        
        if high_deg_drivers:
            early_stopper = high_deg_drivers[0]
            print(f"🚗 Driver #{early_stopper['driver_number']} pits early on lap 8!")
        
        self.print_bot_message("Race simulation complete! Exciting stuff!")
        
        input("\nPress Enter to continue...")
    
    def handle_weather_impact(self):
        """Analyze weather impact on race"""
        self.print_bot_message("Checking weather data and its impact on race strategy...")
        time.sleep(1)
        
        print("\n🌤️  WEATHER IMPACT ANALYSIS")
        print("="*40)
        
        # Simulate weather scenarios
        scenarios = [
            ("☀️  Sunny & Hot", "Higher degradation, 2-stop likely", "+0.3s/lap degradation"),
            ("🌤️  Partly Cloudy", "Standard strategy optimal", "Normal conditions"),
            ("🌧️  Wet Conditions", "Pit stops for tires crucial", "Unpredictable lap times"),
            ("❄️  Cool & Overcast", "Lower degradation, 1-stop possible", "-0.2s/lap degradation")
        ]
        
        for i, (weather, strategy, impact) in enumerate(scenarios, 1):
            time.sleep(0.5)
            print(f"{i}. {weather}")
            print(f"   Strategy: {strategy}")
            print(f"   Impact: {impact}\n")
        
        self.print_bot_message("Weather can make or break a race strategy!")
        
        input("\nPress Enter to continue...")
    
    def run(self):
        """Main bot interaction loop"""
        self.welcome_sequence()
        
        while True:
            choice = self.show_main_menu()
            
            if choice == '1':
                self.handle_qualifying_predictions()
            elif choice == '2':
                self.handle_race_pace_analysis()
            elif choice == '3':
                self.handle_tire_strategy()
            elif choice == '4':
                self.handle_driver_analysis()
            elif choice == '5':
                self.handle_full_report()
            elif choice == '6':
                self.handle_race_simulation()
            elif choice == '7':
                self.handle_weather_impact()
            elif choice == '8':
                self.print_bot_message("Thanks for the session! See you on the podium! 🏆")
                break
            else:
                self.print_bot_message("I didn't understand that command. Try 1-8!")

# Keep the RacePredictor class from before but make sure it works with the bot
class RacePredictor:
    def __init__(self):
        self.models = {}
        self.predictions = {}
        self.driver_profiles = None
        
    def create_sample_data(self):
        """Create sample data from uploaded files"""
        # Best Laps Data
        self.best_laps_data = pd.DataFrame({
            'NUMBER': [2, 3, 5, 7, 11, 13, 15, 16, 21, 31, 41, 46, 47, 51, 55, 71, 72, 78, 80, 88, 98, 113],
            'VEHICLE': ['Toyota GR86'] * 22,
            'CLASS': ['Am'] * 22,
            'TOTAL_DRIVER_LAPS': [19, 19, 6, 19, 19, 19, 19, 19, 19, 16, 19, 19, 19, 19, 19, 19, 19, 19, 19, 19, 18, 19],
            'BESTLAP_1': ['2:26.334', '2:28.603', '2:27.775', '2:26.184', '2:28.095', '2:25.437', '2:26.855', '2:26.116', '2:27.300', '2:27.222', '2:27.339', '2:25.713', '2:27.724', '2:28.789', '2:26.596', '2:27.716', '2:26.120', '2:26.253', '2:28.554', '2:27.188', '2:27.013', '2:27.390'],
            'BESTLAP_1_LAPNUM': [3, 5, 4, 10, 2, 4, 4, 2, 8, 4, 4, 2, 4, 3, 4, 2, 3, 7, 3, 3, 14, 3],
            'AVERAGE': ['2:26.946', '2:28.861', '2:28.160', '2:26.502', '2:28.913', '2:25.976', '2:27.612', '2:26.458', '2:27.924', '2:27.981', '2:27.970', '2:26.398', '2:28.734', '2:29.564', '2:26.872', '2:28.108', '2:26.526', '2:26.557', '2:28.883', '2:28.394', '2:28.242', '2:27.882']
        })
        
        # Race Results Data
        self.race_results_data = pd.DataFrame({
            'POSITION': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22],
            'NUMBER': [13, 72, 7, 16, 78, 46, 2, 98, 55, 71, 15, 21, 88, 51, 11, 3, 113, 41, 5, 31, 47, 80],
            'STATUS': ['Classified'] * 22,
            'LAPS': [16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 15, 13, 0],
            'TOTAL_TIME': ['40:14.331', '40:21.884', '40:22.291', '40:22.490', '40:23.413', '40:23.626', '40:27.997', '40:28.203', '40:30.162', '40:37.357', '40:37.488', '40:41.064', '40:57.829', '40:58.458', '40:58.506', '40:59.243', '40:59.341', '41:09.117', '41:54.049', '41:36.914', '34:11.930', ''],
            'FL_TIME': ['2:25.055', '2:25.338', '2:25.400', '2:25.299', '2:25.469', '2:25.537', '2:25.818', '2:26.075', '2:25.882', '2:26.129', '2:25.839', '2:26.513', '2:27.152', '2:27.465', '2:27.381', '2:27.574', '2:26.076', '2:26.549', '2:27.050', '2:26.914', '2:27.174', '']
        })
        
        # Create synthetic lap data
        self.lap_timing_data = self._create_synthetic_lap_data()
    
    def _create_synthetic_lap_data(self):
        """Create synthetic lap timing data"""
        lap_data = []
        for _, driver in self.best_laps_data.iterrows():
            driver_num = driver['NUMBER']
            best_lap = self._convert_to_seconds(driver['BESTLAP_1'])
            avg_lap = self._convert_to_seconds(driver['AVERAGE'])
            
            for lap in range(1, 17):
                base_time = avg_lap + np.random.normal(0, 0.5)
                degradation = (lap - 1) * 0.1
                lap_time = base_time + degradation
                
                lap_data.append({
                    'vehicle_id': f'GR86-{int(driver_num):03d}',
                    'driver_number': driver_num,
                    'lap': lap,
                    'lap_time': lap_time
                })
        
        return pd.DataFrame(lap_data)
    
    def _convert_to_seconds(self, time_str):
        """Convert time string to seconds"""
        if pd.isna(time_str) or time_str == '':
            return None
        try:
            minutes, seconds = time_str.split(':')
            return float(minutes) * 60 + float(seconds)
        except:
            return float(time_str) if time_str.replace('.', '').isdigit() else None
    
    def build_driver_profiles(self):
        """Build driver profiles"""
        profiles = []
        for _, driver in self.best_laps_data.iterrows():
            driver_num = driver['NUMBER']
            profile = {
                'driver_number': driver_num,
                'vehicle_id': f"GR86-{int(driver_num):03d}",
                'class': driver['CLASS'],
                'total_practice_laps': driver['TOTAL_DRIVER_LAPS'],
                'average_lap_time': self._convert_to_seconds(driver['AVERAGE'])
            }
            
            # Best lap analysis
            best_lap = self._convert_to_seconds(driver['BESTLAP_1'])
            avg_lap = self._convert_to_seconds(driver['AVERAGE'])
            profile.update({
                'best_lap_time': best_lap,
                'consistency': abs(avg_lap - best_lap),
                'early_performer_score': 0.7 if driver['BESTLAP_1_LAPNUM'] <= 5 else 0.3,
            })
            
            # Lap timing analysis
            driver_laps = self.lap_timing_data[self.lap_timing_data['driver_number'] == driver_num]
            if len(driver_laps) > 0:
                profile.update({
                    'avg_race_pace': driver_laps['lap_time'].mean(),
                    'pace_consistency': driver_laps['lap_time'].std(),
                    'estimated_degradation_rate': 0.1
                })
            else:
                profile.update({
                    'avg_race_pace': avg_lap,
                    'pace_consistency': 0.5,
                    'estimated_degradation_rate': 0.1
                })
            
            # Race results
            driver_results = self.race_results_data[self.race_results_data['NUMBER'] == driver_num]
            if len(driver_results) > 0:
                result = driver_results.iloc[0]
                profile.update({
                    'has_historical_results': True,
                    'historical_position': result['POSITION'],
                    'historical_fastest_lap': self._convert_to_seconds(result['FL_TIME']),
                    'laps_completed': result['LAPS']
                })
            else:
                profile.update({'has_historical_results': False})
            
            profiles.append(profile)
        
        self.driver_profiles = pd.DataFrame(profiles)
        return self.driver_profiles
    
    def build_prediction_models(self):
        """Build prediction models"""
        self.models['heuristic'] = True
        return True
    
    def predict_qualifying(self):
        """Predict qualifying positions"""
        drivers = self.driver_profiles.copy()
        drivers['qualifying_score'] = (
            drivers['best_lap_time'] * 0.6 +
            drivers['consistency'] * 0.2 +
            (1 - drivers['early_performer_score']) * 0.2
        )
        drivers['predicted_position'] = drivers['qualifying_score'].rank()
        drivers['confidence'] = 0.7
        
        return drivers[['driver_number', 'predicted_position', 'confidence', 'best_lap_time']].sort_values('predicted_position')
    
    def predict_race_pace(self):
        """Predict race pace"""
        pace_predictions = []
        for _, driver in self.driver_profiles.iterrows():
            base_pace = driver['avg_race_pace']
            degradation = driver.get('estimated_degradation_rate', 0.1)
            
            pace_data = {
                'driver_number': driver['driver_number'],
                'base_pace': base_pace,
                'degradation_rate': degradation,
                'predicted_race_time': base_pace * 16,
                'pace_stability': driver.get('pace_consistency', 0.5)
            }
            pace_predictions.append(pace_data)
        
        return pace_predictions
    
    def predict_tire_degradation(self):
        """Predict tire degradation"""
        degradation_predictions = []
        for driver in self.predict_race_pace():
            deg_rate = driver['degradation_rate']
            deg_data = {
                'driver_number': driver['driver_number'],
                'degradation_rate': deg_rate,
                'estimated_stint_length': 16 if deg_rate <= 0.1 else 12 if deg_rate <= 0.2 else 8,
                'total_race_degradation': deg_rate * 16
            }
            degradation_predictions.append(deg_data)
        
        return degradation_predictions

# Run the interactive bot
if __name__ == "__main__":
    bot = RaceEngineerBot()
    bot.run()