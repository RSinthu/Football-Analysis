from utils import read_video, save_video
from trackers import Tracker
import cv2
import numpy as np
from team_assigner import TeamAssigner
from player_ball_assigner import PlayerBallAssigner

def main():
    print("="*50)
    print("FOOTBALL ANALYSIS - OBJECT DETECTION ONLY")
    print("="*50)
    
    # Read Video
    print("\n[1/5] Reading video...")
    video_frames = read_video('input_videos/08fd33_4.mp4')
    print(f"✓ Loaded {len(video_frames)} frames")

    # Initialize Tracker
    print("\n[2/5] Initializing tracker...")
    tracker = Tracker('models/best.pt')
    print("✓ Tracker initialized")

    # Get tracks
    print("\n[3/5] Detecting and tracking objects...")
    tracks = tracker.get_object_tracks(video_frames,
                                       read_from_stub=True,  # Change to False first time
                                       stub_path='stubs/track_stubs.pkl')
    print("✓ Object tracking complete")

    # Interpolate Ball Positions
    print("\n[4/5] Interpolating ball positions...")
    tracks["ball"] = tracker.interpolate_ball_positions(tracks["ball"])
    print("✓ Ball positions interpolated")

    # Assign Player Teams
    print("\n[5/5] Assigning teams...")
    team_assigner = TeamAssigner()
    team_assigner.assign_team_color(video_frames[0], 
                                    tracks['players'][0])
    
    for frame_num, player_track in enumerate(tracks['players']):
        for player_id, track in player_track.items():
            team = team_assigner.get_player_team(video_frames[frame_num],   
                                                 track['bbox'],
                                                 player_id)
            tracks['players'][frame_num][player_id]['team'] = team 
            tracks['players'][frame_num][player_id]['team_color'] = team_assigner.team_colors[team]

    # Assign Ball Acquisition
    player_assigner = PlayerBallAssigner()
    team_ball_control = []
    for frame_num, player_track in enumerate(tracks['players']):
        ball_bbox = tracks['ball'][frame_num][1]['bbox']
        assigned_player = player_assigner.assign_ball_to_player(player_track, ball_bbox)

        if assigned_player != -1:
            tracks['players'][frame_num][assigned_player]['has_ball'] = True
            team_ball_control.append(tracks['players'][frame_num][assigned_player]['team'])
        else:
            team_ball_control.append(team_ball_control[-1] if team_ball_control else 1)
    team_ball_control = np.array(team_ball_control)
    print("✓ Teams assigned")

    # Draw output - ONLY bounding boxes with ID and confidence
    print("\n" + "="*50)
    print("DRAWING ANNOTATIONS...")
    print("="*50)
    output_video_frames = tracker.draw_annotations(video_frames, tracks, team_ball_control)
    print("✓ Annotations complete")

    # Display video frames
    print("\n" + "="*50)
    print(f"DISPLAYING {len(output_video_frames)} FRAMES")
    print("="*50)
    print("Press 'q' to quit | Press SPACE to pause")
    print("Window should appear now...\n")
    
    # Create window
    window_name = 'Football Analysis - Detections Only'
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1280, 720)
    
    paused = False
    for i, frame in enumerate(output_video_frames):
        if i % 50 == 0:
            print(f"Frame {i}/{len(output_video_frames)} ({i/len(output_video_frames)*100:.1f}%)")
        
        if not paused:
            cv2.imshow(window_name, frame)
        
        key = cv2.waitKey(40 if not paused else 0) & 0xFF
        
        if key == ord('q'):
            print(f"\n✗ Display stopped at frame {i}")
            break
        elif key == ord(' '):
            paused = not paused
            print(f"{'⏸ Paused' if paused else '▶ Resumed'} at frame {i}")
    
    print("\n✓ Display complete")
    cv2.destroyAllWindows()
    cv2.waitKey(1)

    # Save video
    print("\n" + "="*50)
    print("SAVING VIDEO...")
    print("="*50)
    save_video(output_video_frames, 'output_videos/output_video.avi')
    print("✓ Video saved to output_videos/output_video.avi")
    
    print("\n" + "="*50)
    print("PROCESSING COMPLETE!")
    print("="*50)

if __name__ == '__main__':
    main()