from datetime import datetime
from bson import ObjectId
from database import get_db

class StudyPlan:
    """Study Plan model for MongoDB"""
    
    @staticmethod
    def create_plan(user_id, course_id, course_name, exam_date, start_date,
                   plan_duration_weeks, difficulty_level, available_hours_per_week,
                   topics, notes=None):
        """Create a new study plan"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        
        plan_data = {
            "user_id": user_id,
            "course_id": course_id,
            "course_name": course_name,
            "exam_date": exam_date,
            "created_at": datetime.utcnow(),
            "start_date": start_date,
            "plan_duration_weeks": plan_duration_weeks,
            "difficulty_level": difficulty_level,
            "available_hours_per_week": available_hours_per_week,
            "topics": topics,
            "total_topics": len(topics),
            "completion_percentage": 0,
            "status": "active",
            "notes": notes or ""
        }
        result = db.study_plans.insert_one(plan_data)
        return result.inserted_id
    
    @staticmethod
    def find_by_id(plan_id):
        """Find study plan by ID"""
        db = get_db()
        if isinstance(plan_id, str):
            plan_id = ObjectId(plan_id)
        return db.study_plans.find_one({"_id": plan_id})
    
    @staticmethod
    def find_by_user(user_id, status=None):
        """Find all study plans for a user"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        
        query = {"user_id": user_id}
        if status:
            query["status"] = status
        
        return list(db.study_plans.find(query).sort("exam_date", 1))
    
    @staticmethod
    def update_topic_status(plan_id, topic_id, status):
        """Update status of a topic in the plan"""
        db = get_db()
        if isinstance(plan_id, str):
            plan_id = ObjectId(plan_id)
        
        # Update topic status
        db.study_plans.update_one(
            {"_id": plan_id, "topics.topic_id": topic_id},
            {"$set": {"topics.$.status": status}}
        )
        
        # Recalculate completion percentage
        plan = db.study_plans.find_one({"_id": plan_id})
        if plan:
            completed = sum(1 for topic in plan.get("topics", []) if topic.get("status") == "completed")
            total = len(plan.get("topics", []))
            completion_percentage = int((completed / total * 100)) if total > 0 else 0
            
            db.study_plans.update_one(
                {"_id": plan_id},
                {"$set": {"completion_percentage": completion_percentage}}
            )
    
    @staticmethod
    def update_status(plan_id, status):
        """Update plan status"""
        db = get_db()
        if isinstance(plan_id, str):
            plan_id = ObjectId(plan_id)
        db.study_plans.update_one(
            {"_id": plan_id},
            {"$set": {"status": status}}
        )
    
    @staticmethod
    def update_topic_status_by_name(user_id, course_id, topic_name, status, course_name=None):
        """Update topic status by topic name for all matching study plans"""
        db = get_db()
        if isinstance(user_id, str):
            user_id = ObjectId(user_id)
        if isinstance(course_id, str):
            course_id = ObjectId(course_id)
        
        print(f"Searching for plans: user_id={user_id}, course_id={course_id}, topic_name={topic_name}, course_name={course_name}")
        
        # First try to find by course_id
        plans = list(db.study_plans.find({
            "user_id": user_id,
            "course_id": course_id,
            "status": "active"
        }))
        
        # If no plans found and course_name provided, try matching by course_name
        if len(plans) == 0 and course_name:
            print(f"No plans found by course_id, trying to match by course_name: {course_name}")
            plans = list(db.study_plans.find({
                "user_id": user_id,
                "course_name": course_name,
                "status": "active"
            }))
        
        print(f"Found {len(plans)} active study plan(s) for user and course")
        
        updated_plans = []
        for plan in plans:
            print(f"Checking plan {plan['_id']} with {len(plan.get('topics', []))} topics")
            # Find the topic with matching topic_name
            topics = plan.get("topics", [])
            topic_found = False
            
            for i, topic in enumerate(topics):
                plan_topic_name = topic.get("topic_name", "").lower().strip()
                search_topic_name = topic_name.lower().strip()
                print(f"  Comparing: '{plan_topic_name}' == '{search_topic_name}'")
                # Case-insensitive topic name matching
                if plan_topic_name == search_topic_name:
                    print(f"  Match found! Updating topic {i} to status '{status}'")
                    # Update this topic's status
                    topics[i]["status"] = status
                    topic_found = True
                    break
            
            if topic_found:
                # Recalculate completion percentage
                completed = sum(1 for t in topics if t.get("status") == "completed")
                total = len(topics)
                completion_percentage = int((completed / total * 100)) if total > 0 else 0
                
                print(f"  Updating plan: {completed}/{total} topics completed = {completion_percentage}%")
                
                # Update the plan
                db.study_plans.update_one(
                    {"_id": plan["_id"]},
                    {"$set": {
                        "topics": topics,
                        "completion_percentage": completion_percentage
                    }}
                )
                updated_plans.append(str(plan["_id"]))
            else:
                print(f"  No matching topic found in plan {plan['_id']}")
        
        return updated_plans

